# Incorrect: treats constraints as parity only (k=2), wrong for general k
import sys

def solve():
    data = sys.stdin.read().strip().split()
    it = iter(data)
    n = int(next(it)); k = int(next(it)); q = int(next(it))
    parent = list(range(n))
    rank = [0]*n
    color = [0]*n  # parity to root, but nonsense when k!=2
    bad = [False]
    def find(x):
        if parent[x]==x: return x
        rx = find(parent[x])
        color[x] ^= color[parent[x]]
        parent[x]=rx
        return parent[x]
    def unite(a,b,w):
        if w%2!=0: req = 1
        else: req = 0
        ra, rb = find(a), find(b)
        if ra==rb:
            if (color[a]^color[b]) != req:
                bad[0] = True
            return
        if rank[ra]<rank[rb]: ra, rb = rb, ra; a, b = b, a
        parent[rb]=ra
        color[rb] = color[a]^color[b]^req
        if rank[ra]==rank[rb]: rank[ra]+=1
    comps = n
    for _ in range(q):
        typ = next(it)
        if typ == '+':
            u = int(next(it))-1; v = int(next(it))-1; w = int(next(it))
            unite(u,v,w); comps -= 1  # wrong: even edges inside component decrement
        elif typ == '-':
            _id = int(next(it))
            pass
        else:
            MOD = 998244353
            if bad[0]:
                print(0)
            else:
                print(pow(2, comps, MOD))  # wrong base and comps tracking

if __name__ == '__main__':
    solve()
