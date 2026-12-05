"""Minimal LLM client (OpenAI or OpenRouter) with per-call cost accounting.

Provider, model and keys come from .env. Prices come from configs/prices.toml; the budget
guard refuses to run a model whose price is unknown (or set PRICE_IN_PER_M / PRICE_OUT_PER_M).
"""
from __future__ import annotations

import os
from dataclasses import dataclass

from openai import OpenAI


@dataclass
class Reply:
    text: str
    input_tokens: int
    output_tokens: int
    cost_usd: float


class LLM:
    def __init__(self, prices: dict[str, tuple[float, float]], model: str | None = None, max_output_tokens: int = 8000):
        provider = os.environ.get("LLM_PROVIDER", "openai")
        if provider == "openrouter":
            self.client = OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], timeout=120.0, max_retries=2,
                                 base_url=os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"))
        else:
            # fail fast: a hung request once stalled every study in C010 for 20 minutes (default 600 s × retries)
            self.client = OpenAI(api_key=os.environ["OPENAI_API_KEY"], timeout=120.0, max_retries=2)
        self.model = model or os.environ.get("PROPOSER_MODEL_FAST", "")
        if not self.model:
            raise ValueError("no model: pass --model or set PROPOSER_MODEL_FAST in .env")
        self.max_output_tokens = max_output_tokens
        if os.environ.get("PRICE_IN_PER_M") and os.environ.get("PRICE_OUT_PER_M"):
            self.price_in, self.price_out = float(os.environ["PRICE_IN_PER_M"]), float(os.environ["PRICE_OUT_PER_M"])
        else:
            key = self.model.split("/", 1)[-1]
            if key not in prices:
                raise ValueError(f"no price for {self.model} in configs/prices.toml; the budget guard needs one")
            self.price_in, self.price_out = prices[key]

    def worst_case_cost(self, prompt_chars: int) -> float:
        """Upper bound for one call: ~3 characters per input token, full output allowance."""
        return (prompt_chars / 3) * self.price_in / 1e6 + self.max_output_tokens * self.price_out / 1e6

    def complete(self, system: str, user: str) -> Reply:
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            max_completion_tokens=self.max_output_tokens,
        )
        u = resp.usage
        cost = u.prompt_tokens * self.price_in / 1e6 + u.completion_tokens * self.price_out / 1e6
        return Reply(resp.choices[0].message.content or "", u.prompt_tokens, u.completion_tokens, cost)

    def session(self, system: str, tools: list[dict]) -> "ToolSession":
        return ToolSession(self, system, tools)


class ToolSession:
    """A multi-turn conversation with tools. OpenAI models use the Responses API (reasoning models
    such as gpt-6-luna accept tools only there); OpenRouter uses Chat Completions."""

    def __init__(self, llm: LLM, system: str, tools: list[dict]):
        self.llm, self.system, self.tools = llm, system, tools
        self.responses = os.environ.get("LLM_PROVIDER", "openai") != "openrouter"
        self.previous: str | None = None
        self.messages: list[dict] = [{"role": "system", "content": system}]
        self.chars = len(system)

    def send(self, user: str | None = None, tool_results: list[tuple[str, str]] | None = None):
        """Send a user message or tool outputs. Returns (text, calls, cost, input tokens, output tokens);
        calls are dicts with id, name and arguments (a JSON string)."""
        self.chars += len(user or "") + sum(len(o) for _, o in tool_results or [])
        if self.responses:
            items = ([{"role": "user", "content": user}] if user else []) + \
                    [{"type": "function_call_output", "call_id": cid, "output": out} for cid, out in tool_results or []]
            tools = [{"type": "function", **t["function"]} for t in self.tools]
            resp = self.llm.client.responses.create(model=self.llm.model, instructions=self.system, input=items, tools=tools,
                                                    max_output_tokens=self.llm.max_output_tokens, previous_response_id=self.previous)
            self.previous = resp.id
            calls = [{"id": it.call_id, "name": it.name, "arguments": it.arguments} for it in resp.output if it.type == "function_call"]
            text, tin, tout = resp.output_text or "", resp.usage.input_tokens, resp.usage.output_tokens
        else:
            if user:
                self.messages.append({"role": "user", "content": user})
            self.messages += [{"role": "tool", "tool_call_id": cid, "content": out} for cid, out in tool_results or []]
            resp = self.llm.client.chat.completions.create(model=self.llm.model, messages=self.messages, tools=self.tools,
                                                           max_completion_tokens=self.llm.max_output_tokens)
            m, u = resp.choices[0].message, resp.usage
            calls = [{"id": c.id, "name": c.function.name, "arguments": c.function.arguments} for c in (m.tool_calls or [])]
            msg = {"role": "assistant", "content": m.content or ""}
            if calls:
                msg["tool_calls"] = [{"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["arguments"]}}
                                     for c in calls]
            self.messages.append(msg)
            text, tin, tout = m.content or "", u.prompt_tokens, u.completion_tokens
        self.chars += len(text) + sum(len(c["arguments"] or "") for c in calls)
        cost = tin * self.llm.price_in / 1e6 + tout * self.llm.price_out / 1e6
        return text, calls, cost, tin, tout
