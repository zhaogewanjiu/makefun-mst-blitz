import os
# Kruskal with union-by-size, path halving, early exit once the tree is
# complete, and map() parsing over the whole file at C speed.
d = '/input/'
f = os.listdir(d)[0]
a = list(map(int, open(d + f, 'rb').read().split()))
n, m = a[0], a[1]
# Sort (w, u, v) tuples: tuple comparison runs in C and equal weights
# never need a tie-break rule for a correct MST total.
edges = sorted(zip(a[4::3], a[2::3], a[3::3]))
p = list(range(n))
sz = [1] * n
tot = used = 0
need = n - 1
for w, u, v in edges:
    ru = u
    while p[ru] != ru:
        p[ru] = p[p[ru]]
        ru = p[ru]
    rv = v
    while p[rv] != rv:
        p[rv] = p[p[rv]]
        rv = p[rv]
    if ru != rv:
        if sz[ru] < sz[rv]:
            ru, rv = rv, ru
        p[rv] = ru
        sz[ru] += sz[rv]
        tot += w
        used += 1
        if used == need:
            break
os.makedirs('/output', exist_ok=True)
open('/output/' + f[:-3] + '.out', 'w').write(str(tot if used == need else -1) + '\n')
