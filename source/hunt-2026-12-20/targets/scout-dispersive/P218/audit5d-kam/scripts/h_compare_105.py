import math, re
mine = {}
for l in open('/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/scout-dispersive/P218/audit5d-kam/scripts/a_parameters.txt'):
    m = re.match(r'\s+d=(\d) beta=([\d.]+): L_0 = 2\^(\d+);', l)
    if m: mine[(int(m[1]), float(m[2]))] = int(m[3]) * math.log(2)
theirs, on = {}, False
for l in open('/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/scout-dispersive/P218/audit5d/paramsD.txt'):
    if l.startswith('(10.5) alone'): on = True
    m = re.match(r'd=(\d) beta=([\d.]+): log L_0 = ([\d.]+)', l)
    if on and m: theirs[(int(m[1]), float(m[2]))] = float(m[3])
for k in sorted(mine):
    print(k, 'mine %.2f' % mine[k], 'AUDIT5D %.2f' % theirs[k], 'ratio %.4f' % (mine[k] / theirs[k]))
