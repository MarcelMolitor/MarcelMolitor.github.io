"""MOL-ECS-001: structural estimability, not biological effect fitting."""
import itertools
import numpy as np
def rank(rows): return int(np.linalg.matrix_rank(np.array(rows,dtype=float)))
# Genotype g, elapsed challenge time t (2/6 h), intervention-duration d
# No duration manipulation in Kapellos et al.: use fixed d=0 as design placeholder.
gt=list(itertools.product([0,1],repeat=2))
observed=[[1,g,t,g*t,0,0,0,0] for g,t in gt]
# Ideal design: g=CB2 perturbation, t=cell state, d=intervention duration.
ideal=[[1,g,s,g*s,d,g*d,s*d,g*s*d] for g,s,d in itertools.product([0,1],repeat=3)]
# If duration is tied to elapsed challenge time, the columns are aliased.
aliased=[[1,g,t,g*t,t,g*t,t*t,g*t*t] for g,t in gt]
assert rank(observed)==4 and rank(ideal)==8 and rank(aliased)==4
print("Observed genotype x challenge-time rank:",rank(observed[:]))
print("Observation + absent duration rank:",rank(observed))
print("Aliased time/duration rank:",rank(aliased))
print("Independent 2 x 2 x 2 design rank:",rank(ideal))
