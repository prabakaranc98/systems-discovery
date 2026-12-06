# Figures: readable on a phone and on a desktop

GitHub shows an image at most as wide as the column it sits in (about 840 px on a desktop, 360 px on a phone) and never enlarges it. A figure drawn 1,300 px wide with 8 pt labels therefore shows those labels at about 5 px on a desktop and 2 px on a phone. On 2026-12-06 every one of the README's 12 figures failed for this reason (table below). The rules here fix that, and `csd figlint` checks them as numbers.

## The rules

| | Rule | Why |
|---|---|---|
| **Size** | Charts are 7.5 in wide (720 px; `plotstyle.WIDTH`). Diagrams are 720–800 px wide. Nothing is wider than 1,000 px | the column shows it at full size; wider only shrinks the text |
| **Type** | Body text 12 pt, nothing under 11 pt, titles 13–14 pt (`plotstyle.RC`). Diagrams: 16 px body, 19 px headings | about 8 px on a phone, 15–16 px on a desktop |
| **Layout** | At most 2 panels across (3 for small graphs), more panels in rows. Width over height at most 2.4; taller is fine | a phone scrolls down easily, not sideways |
| **Message** | One message per figure. The title states the finding, not the axes | the figure is read in seconds, or not at all |
| **Labels** | Direct labels on the marks; a legend only when there are more than four series; highlight 1–3 series and grey the rest | no back and forth between the marks and a legend |
| **Colour** | The house palette (pracha.me greens: ink, pencil, one wash, one accent). Right against wrong: green `#2e6b27` and light orange `#e8964a`, apart in lightness so colour-blind readers see them (dataviz validator: protan ΔE 20.4); these two mean right and wrong and nothing else. Up to three highlighted series with no such meaning: ink, blue `#3f6fb0`, brown `#a8662a` (protan ΔE 20.0); the rest grey. Colour never carries meaning alone: it comes with a label, a position or a shape | colour-blind readers; print |
| **Dark theme** | Charts keep an opaque white background. Diagrams switch to night colours with `prefers-color-scheme` | dark text on a transparent background disappears in a dark theme |
| **Diagrams** | Filled blocks with rounded corners (radius 14), tinted by role, no hard outlines; ink arrows; at most three short lines per block; details go in the text, not the figure | clean for teaching and research figures; fewer words survive scaling |

**Block tints, by role** (day; night uses deeper tones of the same hue):

| Role | Tint | Used for |
|---|---|---|
| agent | green | the discovery agent and what it does |
| evaluator | sand | the truth, scoring, anything the agent never sees |
| data | blue-grey | data, records, the workspace |
| meta | lavender | the meta-loop and the analyst |
| check | pale green-grey | checks, guards, rules |
| focus | the wash (deeper green) | the one block the figure is about |

## The check

```bash
uv run csd figlint README.md results/HYPOTHESES.md   # every SVG the pages link, measured
```

For each figure it reports the natural width, width over height, the smallest text on a desktop, the body text on a phone, and whether it survives a dark theme. A figure passes when:
- the smallest text is at least 11 px on a desktop;
- the body text is at least 7.5 px on a phone (a phone user can still zoom);
- width over height is at most 2.4;
- it is at most 1,000 px wide;
- it has a background or night colours.

The test suite runs the same check on the README, so a figure that becomes unreadable fails the tests.

## Before (2026-12-06)

| Figure | Width | Smallest text, desktop | Body text, phone |
|---|---|---|---|
| journey | 1,000 px | 8.4 px | 4.3 px |
| systems graphs | 1,233 px | 6.4 px | 2.7 px |
| identified graphs | 1,290 px | 5.5 px | 2.3 px |
| identified systems simulated | 1,663 px | 4.0 px | 2.5 px |
| hypothesis trees | 1,768 px | 3.7 px | 1.6 px |
| evaluation | 1,331 px | 6.7 px | 3.1 px |
| generations | 1,136 px | 6.4 px | 3.6 px |
| meta-loop | 1,000 px | 8.4 px | 4.3 px |
| tier-0 loop | 940 px | 8.9 px | 4.6 px |
| tier-0 tree | 850 px | 9.9 px | 5.1 px |
| progress across conditions | 1,518 px | 4.4 px | 1.9 px |
| direction of hypothesis testing | 1,043 px | 7.0 px | 3.9 px |

After: [the current check](#the-check), run on the README.
