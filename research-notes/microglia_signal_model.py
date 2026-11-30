"""Illustrative downstream response filters, not calibrated calcium or ERK kinetics."""
import math
import json
from microglia_time_model import simulate

def filter_step(y, drive, dt, tau):
    if not all(math.isfinite(x) for x in (y,drive,dt,tau)) or dt<0 or tau<=0:
        raise ValueError("Invalid response parameters")
    return y+(drive-y)*(-math.expm1(-dt/tau))

def downstream(points, tau_ca=2., tau_erk=10., ca_weights=(.2,1.,.5), erk_weights=(1.,.5,.3)):
    if not points or not all(math.isfinite(x) for x in (*ca_weights,*erk_weights,tau_ca,tau_erk)) or min(tau_ca,tau_erk)<=0:
        raise ValueError("Invalid model")
    ca=erk=0.
    out=[]
    prev=None
    for p in points:
        t,x,y=(p[k] for k in ("time","signal_cb2","signal_gpr55"))
        if not all(math.isfinite(v) for v in (t,x,y)) or (prev is not None and t<=prev[0]):
            raise ValueError("Invalid time series")
        if prev is not None:
            dt=t-prev[0]
            ca=filter_step(ca,prev[1],dt,tau_ca)
            erk=filter_step(erk,prev[2],dt,tau_erk)
        dc=ca_weights[0]*x+ca_weights[1]*y+ca_weights[2]*x*y
        de=erk_weights[0]*x+erk_weights[1]*y+erk_weights[2]*x*y
        out.append({"time":t,"calcium_response":ca,"erk_response":erk,"calcium_drive":dc,"erk_drive":de})
        prev=(t,dc,de)
    return out

def self_test():
    assert filter_step(0,1,0,1)==0
    assert math.isclose(filter_step(0,1,1,1),1-math.exp(-1))
    assert math.isclose(filter_step(1,0,1,1),math.exp(-1))
    assert math.isclose(filter_step(filter_step(.2,1,2,3),1,4,3),filter_step(.2,1,6,3))
    zero=downstream(simulate(c1=0,c2=0))
    assert all(p["calcium_response"]==p["erk_response"]==0 for p in zero)
    p=downstream(simulate())
    assert p[0]["calcium_response"]==p[0]["erk_response"]==0
    assert all(math.isfinite(q[k]) for q in p for k in ("calcium_response","erk_response"))
    assert p[-1]["calcium_response"]<p[120]["calcium_response"]
    assert p[-1]["erk_response"]<p[120]["erk_response"]
    fine=downstream(simulate(dt=.125))
    assert abs(p[-1]["erk_response"]-fine[-1]["erk_response"])<.005
    try: filter_step(0,1,1,0)
    except ValueError: pass
    else: raise AssertionError("Invalid time constant accepted")

if __name__=="__main__":
    self_test()
    print(json.dumps({"scope":"Synthetic normalized signal responses; weights and time constants are arbitrary, not measured pathway specificity","points":downstream(simulate())},indent=2))
