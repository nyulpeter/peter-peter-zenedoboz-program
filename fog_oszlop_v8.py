import re
from collections import defaultdict

def beolvas(nev):
    pts = []
    with open(nev) as f:
        for sor in f:
            m = re.match(r'\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)', sor)
            if m:
                pts.append(tuple(float(v) for v in m.groups()))
    return pts

import sys
fnev = sys.argv[1] if len(sys.argv) > 1 else 'fesu_v8.stl'
pts = beolvas(fnev)
print('fajl:', fnev)
print('csucsok:', len(pts))
oszl = defaultdict(list)
for x, y, z in pts:
    oszl[round(x, 3)].append(y)
print('oszlopok:', len(oszl))
print('X, Ymin, Ymax, hossz')
for x in sorted(oszl):
    ys = oszl[x]
    print(x, round(min(ys), 3), round(max(ys), 3), round(max(ys) - min(ys), 3))
