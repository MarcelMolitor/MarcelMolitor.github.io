from scipy.stats import t,nct
import math,json
def power(n,df,ncp,alpha=.05):
 c=t.ppf(1-alpha/2,df);return float(nct.cdf(-c,df,ncp)+nct.sf(c,df,ncp))
out={}
for d in (.25,.5,.75,1,1.5,2):
 # independent n per 8-cell design, contrast sum of eight signed group means, common SD sigma
 # d = triple contrast / within-cell sigma
 independent=next(n for n in range(2,10001) if power(n,8*(n-1),d*math.sqrt(n/8))>=.8)
 # blocked: d is mean donor-specific contrast / SD of donor contrast (not same denominator)
 blocked=next(n for n in range(2,10001) if power(n,n-1,d*math.sqrt(n))>=.8)
 out[str(d)]={'independent_n_per_cell':independent,'independent_total':8*independent,'blocked_donors':blocked}
print(json.dumps(out,indent=2))
