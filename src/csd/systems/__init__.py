"""Systems with known (or physics-given) truth, for causal and dynamical discovery.

Each module gives: data (simulated or real), variable names and units, a train/validation/held-out
split, and the truth it can be scored against:
  particles  coupled particles in double-well potentials (Langevin): full truth, graph and equations
  grid       a power grid of swing-equation buses on a known line network: full truth
  ev         real electric-vehicle drives (VED, Apache-2.0): partial truth from vehicle physics
  biology    a gene regulatory network (DREAM4 in-silico, 10 genes): gold-standard graph, interventions
"""
