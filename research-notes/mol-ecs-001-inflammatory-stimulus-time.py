import itertools,math,json
# Figure 6H and 7H approximate graphical-summary values, common time points only.
# LPS8, IFNg8, LPS24, IFNg24
v=(.42,2.05,.45,.40)
def contrast(x):return (x[3]-x[2])-(x[1]-x[0])
def logcontrast(x):return math.log2((x[3]/x[2])/(x[1]/x[0]))
out={'nominal_difference':round(contrast(v),4),'nominal_log2_ratio_of_ratios':round(logcontrast(v),4),'bounds':{}}
for e in (0,.05,.1,.2):
 x=[tuple(a+b for a,b in zip(v,d)) for d in itertools.product((-e,e),repeat=4)]
 out['bounds'][str(e)]={'linear':[round(min(map(contrast,x)),4),round(max(map(contrast,x)),4)],'log2':[round(min(map(logcontrast,x)),4),round(max(map(logcontrast,x)),4)]}
assert out['bounds']['0.2']['linear'][1]<0
print(json.dumps(out,indent=2))
