import re
src=open('transport_q2_long.py').read()
exec(src[:src.index('brute_check()\nfor J')])
for J in (100,200,400):
    row=[]
    for fac in (4,8,16,32):
        r,law=run(J,fac/J,0.0005 if J<400 else 0.00025)
        row.append((fac,round(r,3),f'{law:.0e}'))
    print(J,row,flush=True)
