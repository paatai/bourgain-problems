import numpy as np
from linear_test import system
np.set_printoptions(linewidth=170,precision=2,suppress=True)
for tau in (0.2,0.5,1.0):
    J=8
    A,g=system(J,tau);B=np.linalg.inv(A)
    for name,M in (('A',A),('A^-1',B)):
        T=np.array([[np.abs(M[np.ix_(g==i,g==j)]).sum(1).max() for j in range(1,J+1)] for i in range(1,J+1)])
        print('tau',tau,name,'rows: generation of the output, columns: generation of the input');print(T)
