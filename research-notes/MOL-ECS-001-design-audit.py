"""Structural identifiability audit; published design metadata only, no biological measurements.
Factor coding: ligand (A), state (S), independently assigned exposure duration (T).
Rows are distinct design cells, not biological samples. Saturated treatment-coded model.
"""
from itertools import product
import json
from pathlib import Path
import numpy as np

TERMS = ['intercept','A','S','T','A:S','A:T','S:T','A:S:T']
def matrix(cells):
    return np.array([[1,a,s,t,a*s,a*t,s*t,a*s*t] for a,s,t in cells], dtype=float)
def audit(cells):
    x=matrix(cells)
    rank=int(np.linalg.matrix_rank(x))
    return {'distinct_cells':len(cells),'rank':rank,'parameters':8,
            'estimable_coefficients':{term:bool(np.linalg.matrix_rank(np.vstack([x,np.eye(8)[i]]))==rank) for i,term in enumerate(TERMS)},
            'missing_cells':[list(c) for c in product([0,1],repeat=3) if c not in cells]}

# T=0 is a reference label for a single fixed duration, not a claim that the duration was zero.
# A=0 for GSE60903 denotes no ligand manipulation. IL-4 excluded from binary state coding.
# A genetic perturbation is NOT recoded as acute ligand treatment.
cases={
 'complete_factorial_reference': list(product([0,1],repeat=3)),
 'GSE60903_unstimulated_vs_LPS_IFNg_no_ligand': [(0,0,0),(0,1,0)],
 'Glia_2026_JWH133_vs_vehicle_fixed_1h': list(product([0,1],[0,1],[0])),
 'Meningitis_2020_infected_cytokine_illustrative_elapsed_time_proxy': list(product([0,1],[1],[0,1])),
}
results={key:audit(cells) for key,cells in cases.items()}
assert results['complete_factorial_reference']['rank']==8
assert results['GSE60903_unstimulated_vs_LPS_IFNg_no_ligand']['rank']==2
assert results['Glia_2026_JWH133_vs_vehicle_fixed_1h']['rank']==4
assert results['Glia_2026_JWH133_vs_vehicle_fixed_1h']['estimable_coefficients']['A:S']
assert not results['Glia_2026_JWH133_vs_vehicle_fixed_1h']['estimable_coefficients']['A:S:T']
assert not results['Meningitis_2020_infected_cytokine_illustrative_elapsed_time_proxy']['estimable_coefficients']['A:S:T']
output={'scope':'Design metadata only. Meningitis elapsed time proxy is not independently assigned exposure duration. No fitted biological effects. Coefficients depend on reference coding; rank and triple contrast identifiability do not.', 'results':results,'assertions':'passed'}
Path(__file__).with_name('MOL-ECS-001-design-audit.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:{'rank':v['rank'],'triple_estimable':v['estimable_coefficients']['A:S:T']} for k,v in results.items()},indent=2))
