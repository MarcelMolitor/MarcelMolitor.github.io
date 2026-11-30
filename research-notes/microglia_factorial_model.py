"""MOL-ECS-002: synthetic additive-scale factorial model, not biological data."""
import json
import math
from itertools import product

def simulate(baseline=0., cb2=1., gpr55=1., inflammation=0., interaction=0., moderation=0.):
    params=(baseline,cb2,gpr55,inflammation,interaction,moderation)
    if not all(math.isfinite(x) for x in params):
        raise ValueError("Parameters must be finite")
    y={(a,b,s):baseline+cb2*a+gpr55*b+inflammation*s+
       interaction*a*b+moderation*a*b*s for a,b,s in product((0,1),repeat=3)}
    contrasts=[y[1,1,s]-y[1,0,s]-y[0,1,s]+y[0,0,s] for s in (0,1)]
    return {"conditions":[{"cb2":a,"gpr55":b,"inflammation":s,"response":v} for (a,b,s),v in y.items()],
            "basal_interaction":contrasts[0],"inflammatory_interaction":contrasts[1],
            "state_moderation":contrasts[1]-contrasts[0]}

def self_test():
    for i,m in product((-1.,0.,1.),repeat=2):
        r=simulate(interaction=i,moderation=m)
        assert math.isclose(r["basal_interaction"],i)
        assert math.isclose(r["inflammatory_interaction"],i+m)
        assert math.isclose(r["state_moderation"],m)
    assert simulate(baseline=3,cb2=-2,gpr55=4,inflammation=5)["state_moderation"]==0

if __name__=="__main__":
    self_test()
    print(json.dumps({"scope":"Synthetic illustrative responses in arbitrary units; no fitted parameters or biological predictions",
                      "scenarios":{k:simulate(interaction=0,moderation=m) for k,m in
                                   [("independent",0),("enhancement",1),("attenuation",-1)]}},indent=2))
