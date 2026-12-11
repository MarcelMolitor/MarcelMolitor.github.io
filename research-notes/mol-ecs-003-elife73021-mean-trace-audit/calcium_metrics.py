"""MOL-ECS-003: trace features; synthetic unit tests, not biological evidence."""
import csv,math,statistics
from pathlib import Path

def features(t,y,baseline_end,threshold):
    if len(t)!=len(y) or len(t)<3 or any(not math.isfinite(x) for x in t+y) or any(b<=a for a,b in zip(t,t[1:])):
        raise ValueError("Invalid time series")
    baseline=[v for ti,v in zip(t,y) if ti<=baseline_end]
    if not baseline: raise ValueError("Missing baseline")
    f0=statistics.median(baseline)
    if f0<=0 or threshold<=0: raise ValueError("Positive baseline and threshold required")
    points=[(ti,(v-f0)/f0) for ti,v in zip(t,y) if ti>=baseline_end]
    if len(points)<2 or points[0][0]!=baseline_end: raise ValueError("Baseline end must coincide with sample")
    area=0.;duration=0.;events=0
    active=points[0][1]>threshold
    if active: events=1
    for (a,x),(b,z) in zip(points,points[1:]):
        dt=b-a
        # Exact trapezoid area above zero with linear crossing correction.
        if x>=0 and z>=0: area+=dt*(x+z)/2
        elif x*z<0: area+=dt*max(x,z)**2/(2*abs(z-x))
        if x>threshold and z>threshold:duration+=dt
        elif (x>threshold)!=(z>threshold):
            duration+=dt*(max(x,z)-threshold)/abs(z-x)
            if z>threshold:events+=1
    return {'peak_dF_F0':max(v for _,v in points),'positive_auc':area,'time_above_threshold':duration,'event_count':events}

def run_tests():
    t=list(range(13))
    # Equal peak and AUC by construction, two triangular pulses vs one broader pulse.
    examples={'single':[0,0,0,0,0,0.5,1,0.5,0,0,0,0,0],
              'double':[0,0,0,0,1,0,0,1,0,0,0,0,0]}
    results={k:features(t,[100*(1+v) for v in vals],2,0.25) for k,vals in examples.items()}
    a,b=results.values()
    assert a['peak_dF_F0']==b['peak_dF_F0']==1
    assert math.isclose(a['positive_auc'],b['positive_auc']) and a['positive_auc']==2
    assert a['event_count']==1 and b['event_count']==2
    assert math.isclose(features([0,1,3],[100,100,200],1,.5)['time_above_threshold'],1)
    assert math.isclose(features([0,1,2,4],[100,100,50,150],1,.25)['positive_auc'],.25)
    for args in [([0,0,1],[1,1,1],0,.5),([0,1,2],[0,0,1],1,.5)]:
        try: features(*args); raise AssertionError('expected error')
        except ValueError:pass
    with open(Path(__file__).parent/'synthetic_results.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['trace',*a]);w.writeheader()
        for k,v in results.items():w.writerow({'trace':k,**v})
    print(results);print('5 test assertions + 2 invalid-input cases passed')
if __name__=='__main__':run_tests()
