"""Illustrative concentration-response model; no fitted biological parameters."""
import math
import json

def hill(c, ec50=1., h=1.):
    if not all(math.isfinite(x) for x in (c, ec50, h)) or c<0 or ec50<=0 or h<=0:
        raise ValueError("Invalid Hill parameters")
    if c==0: return 0.
    z=h*(math.log(c)-math.log(ec50))
    return 1/(1+math.exp(-z)) if z>=0 else math.exp(z)/(1+math.exp(z))

def response(c1,c2,state=0,ec1=1.,ec2=1.,h1=1.,h2=1.,w1=1.,w2=1.,interaction=0.,moderation=0.):
    if state not in (0,1) or not all(math.isfinite(x) for x in (w1,w2,interaction,moderation)):
        raise ValueError("Invalid model parameters")
    a,b=hill(c1,ec1,h1),hill(c2,ec2,h2)
    additive=w1*a+w2*b
    term=(interaction+moderation*state)*a*b
    return {"activation_cb2":a,"activation_gpr55":b,"additive":additive,"interaction":term,"combined":additive+term}

def self_test():
    assert hill(0)==0 and hill(1)==.5
    assert hill(.1)<hill(1)<hill(10)
    assert response(0,0)["combined"]==0
    assert response(1,0,moderation=2,state=1)["interaction"]==0
    assert response(1,1)["combined"]==1
    assert response(1,1,moderation=2,state=1)["combined"]==1.5
    assert response(1,1,moderation=-2,state=1)["combined"]==.5
    assert response(1,1,moderation=2,state=0)["combined"]==1
    for args in [(-1,1,1),(1,0,1),(1,1,0)]:
        try: hill(*args)
        except ValueError: pass
        else: raise AssertionError("Invalid input accepted")

if __name__=="__main__":
    self_test()
    print(json.dumps({"scope":"Synthetic normalized concentration units, not measured potency or efficacy","scenarios":[{"concentration":c,"independent":response(c,c)["combined"],"enhanced":response(c,c,state=1,moderation=1)["combined"],"attenuated":response(c,c,state=1,moderation=-1)["combined"]} for c in (.01,.1,1,10,100)]},indent=2))
