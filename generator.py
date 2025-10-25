#!/usr/bin/env python3
import random

def gen(n=6, k=10, q=20, seed=0):
    random.seed(seed)
    ops = []
    adds = []
    next_id = 0
    for _ in range(q):
        t = random.randrange(3)
        if t==0 or not adds:
            u = random.randrange(1, n+1)
            v = random.randrange(1, n+1)
            w = random.randrange(0, k)
            next_id += 1
            adds.append(next_id)
            ops.append(f"+ {u} {v} {w}")
        elif t==1 and adds:
            idx = random.choice(adds)
            adds.remove(idx)
            ops.append(f"- {idx}")
        else:
            ops.append("?")
    return n, k, q, ops

if __name__ == '__main__':
    n,k,q,ops = gen()
    print(n,k,q)
    print('\n'.join(ops))
