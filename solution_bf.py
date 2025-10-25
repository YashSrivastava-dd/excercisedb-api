#!/usr/bin/env python3
# Brute force for small n to validate logic (very slow)
import sys
from itertools import product

MOD = 998244353

def solve():
    data = sys.stdin.read().strip().split()
    it = iter(data)
    n = int(next(it)); k = int(next(it)); q = int(next(it))
    add_id = 0
    active = {}
    answers = []
    for _ in range(q):
        typ = next(it)
        if typ == '+':
            u = int(next(it))-1; v = int(next(it))-1; w = int(next(it)) % k
            add_id += 1
            active[add_id] = (u,v,w)
        elif typ == '-':
            idx = int(next(it))
            active.pop(idx, None)
        else:
            ok = 0
            for vals in product(range(k), repeat=n):
                good = True
                for (u,v,w) in active.values():
                    if (vals[u] - vals[v] - w) % k != 0:
                        good = False
                        break
                if good:
                    ok += 1
            answers.append(ok % MOD)
    print('\n'.join(map(str, answers)))

if __name__ == '__main__':
    solve()
