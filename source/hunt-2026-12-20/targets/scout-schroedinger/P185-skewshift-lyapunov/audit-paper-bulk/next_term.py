# size of the next term of (5.4) for eps -> 0:  -sum_m cos(m beta) J_{2m}(2 m s)/m, supremum over beta, times sqrt(s)
import numpy as np
from scipy.special import jv
m=np.arange(1,600); b=np.linspace(0,2*np.pi,4001); C=np.cos(np.outer(b,m))
r=[(np.max(np.abs(C@(jv(2*m,2*m*s)/m)))*np.sqrt(s),s) for s in np.linspace(15,120,1051)]
print('sup over beta of |next term| * sqrt(s), 1051 values 15<=s<=120: max %.4f at s=%.1f, min %.4f at s=%.1f; second bound of Section 8: 1.5'%(max(r)+min(r)))
