"""Synthetic receptor availability model. No biological calibration or real time units."""
import math
import json
from microglia_dose_model import hill

def advance(r, activation, dt, desens, recovery):
    if not all(math.isfinite(x) for x in (r,activation,dt,desens,recovery)):
        raise ValueError("Nonfinite parameters")
    if not 0<=r<=1 or not 0<=activation<=1 or min(dt,desens,recovery)<0:
        raise ValueError("Invalid parameters")
    rate=recovery+desens*activation
    if rate==0: return r
    eq=recovery/rate
    return eq+(r-eq)*math.exp(-rate*dt)

def simulate(duration=60, pulse=30, dt=.25, c1=1., c2=1., d1=.12,d2=.06,r1=.04,r2=.04,interaction=.5):
    if not all(math.isfinite(x) for x in (duration,pulse,dt,c1,c2,d1,d2,r1,r2,interaction)):
        raise ValueError("Nonfinite parameters")
    if not 0<=pulse<=duration or dt<=0 or duration/dt>100000 or min(c1,c2,d1,d2,r1,r2)<0:
        raise ValueError("Invalid simulation")
    t=0.; a=b=1.; points=[]
    while True:
        u,v=(hill(c1),hill(c2)) if t<pulse else (0.,0.)
        x,y=u*a,v*b
        points.append({"time":t,"availability_cb2":a,"availability_gpr55":b,"signal_cb2":x,"signal_gpr55":y,"combined":x+y+interaction*x*y})
        if t>=duration: break
        end=min(duration,t+dt,pulse if t<pulse else duration)
        a=advance(a,u,end-t,d1,r1); b=advance(b,v,end-t,d2,r2)
        t=end
    return points

def self_test():
    assert advance(1,1,1,0,0)==1
    assert math.isclose(advance(1,1,2,.5,0),math.exp(-1))
    assert math.isclose(advance(0,0,2,0,.5),1-math.exp(-1))
    assert math.isclose(advance(.5,1,10,.1,.1),.5)
    assert math.isclose(advance(advance(.8,.5,2,.1,.2),.5,3,.1,.2),advance(.8,.5,5,.1,.2))
    p=simulate()
    assert p[-1]["time"]==60
    assert all(0<=q[k]<=1 for q in p for k in ("availability_cb2","availability_gpr55"))
    assert p[-1]["availability_cb2"]>next(q["availability_cb2"] for q in p if q["time"]==30)
    assert all(q["combined"]==0 for q in p if q["time"]>=30)
    assert all(q["combined"]==0 for q in simulate(c1=0,c2=0))
    assert any(q["time"]==3.1 for q in simulate(duration=5,pulse=3.1,dt=.7))
    try: advance(1,1,-1,.1,.1)
    except ValueError: pass
    else: raise AssertionError("Invalid input accepted")

if __name__=="__main__":
    self_test()
    print(json.dumps({"scope":"Synthetic normalized time and signals; not measured receptor kinetics","points":simulate()},indent=2))
