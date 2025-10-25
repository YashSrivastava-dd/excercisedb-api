# Naive DSU without handling deletions or potentials (INCORRECT)
import sys

def solve():
    data = sys.stdin.read().strip().split()
    it = iter(data)
    n = int(next(it)); k = int(next(it)); q = int(next(it))
    parent = list(range(n))
    size = [1]*n
    comps = n
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    def unite(a,b):
        nonlocal comps
        ra, rb = find(a), find(b)
        if ra==rb: return
        if size[ra] < size[rb]: ra, rb = rb, ra
        parent[rb]=ra; size[ra]+=size[rb]; comps-=1
    for _ in range(q):
        typ = next(it)
        if typ == '+':
            u = int(next(it))-1; v = int(next(it))-1; w = int(next(it))
            unite(u,v)
        elif typ == '-':
            _id = int(next(it))
            # ignored (bug)
            pass
        else:
            # assumes always consistent and answers k^components (bug)
            MOD = 998244353
            print(pow(k, comps, MOD))

if __name__ == '__main__':
    solve()
