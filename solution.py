#!/usr/bin/env python3
import sys
from typing import List, Tuple

MOD = 998244353

def read_input() -> Tuple[int, int, int, List[Tuple[str, ...]]]:
    data = sys.stdin.read().strip().split()
    if not data:
        return 0, 0, 0, []
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    q = int(next(it))
    ops: List[Tuple[str, ...]] = []
    add_counter = 0
    for _ in range(q):
        typ = next(it)
        if typ == '+':
            u = int(next(it)) - 1
            v = int(next(it)) - 1
            w = int(next(it))
            add_counter += 1
            ops.append(('+', str(u), str(v), str(w), str(add_counter)))
        elif typ == '-':
            idx = int(next(it))
            ops.append(('-', str(idx)))
        elif typ == '?':
            ops.append(('?',))
        else:
            raise ValueError('Unknown op type: ' + typ)
    return n, k, q, ops

class DSURollback:
    def __init__(self, n: int, k: int) -> None:
        self.n = n
        self.k = k
        self.parent = list(range(n))
        self.size = [1] * n
        # potential[x] = value(x) - value(parent[x]) mod k
        self.potential = [0] * n
        self.stack: List[Tuple] = []
        self.components = n
        self.contradictions = 0

    def find_root_with_potential(self, x: int) -> Tuple[int, int]:
        acc = 0
        while self.parent[x] != x:
            acc = (acc + self.potential[x]) % self.k
            x = self.parent[x]
        return x, acc

    def unite(self, u: int, v: int, w: int) -> None:
        k = self.k
        w %= k
        ru, pu = self.find_root_with_potential(u)
        rv, pv = self.find_root_with_potential(v)
        if ru == rv:
            # Check consistency: (value(u) - value(v)) == w (mod k)
            if (pu - pv - w) % k != 0:
                # record contradiction event for rollback
                self.contradictions += 1
                self.stack.append(('X',))
            else:
                # redundant consistent constraint; no structural changes
                self.stack.append(('0',))
            return
        # attach smaller to larger
        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru
            pu, pv = pv, pu
            w = (-w) % k  # adjust to keep formula unified below
        # Save state for rollback
        self.stack.append(('U', rv, self.parent[rv], self.size[ru], self.potential[rv]))
        # Merge rv under ru
        self.parent[rv] = ru
        # potential[rv] = value(rv) - value(parent[rv]) = value(rv) - value(ru)
        # From equation: value(u) - value(v) = w
        # (pu + value(ru)) - (pv + value(rv)) = w => value(rv) - value(ru) = -w + pu - pv
        self.potential[rv] = (-w + pu - pv) % k
        self.size[ru] += self.size[rv]
        self.components -= 1

    def save(self) -> int:
        return len(self.stack)

    def rollback(self, snap: int) -> None:
        while len(self.stack) > snap:
            rec = self.stack.pop()
            tag = rec[0]
            if tag == 'U':
                _, rv, old_parent, old_size_ru, old_pot_rv = rec
                ru = self.parent[rv]
                self.size[ru] = old_size_ru
                self.parent[rv] = old_parent
                self.potential[rv] = old_pot_rv
                self.components += 1
            elif tag == 'X':
                self.contradictions -= 1
            elif tag == '0':
                # no-op record
                pass
            else:
                raise RuntimeError('Unknown rollback tag')

class SegmentTree:
    def __init__(self, q: int) -> None:
        self.q = q
        self.tree: List[List[Tuple[int, int, int]]] = [[] for _ in range(4 * q)]

    def add(self, idx: int, l: int, r: int, ql: int, qr: int, edge: Tuple[int, int, int]) -> None:
        if ql >= r or qr <= l:
            return
        if ql <= l and r <= qr:
            self.tree[idx].append(edge)
            return
        mid = (l + r) // 2
        self.add(idx * 2, l, mid, ql, qr, edge)
        self.add(idx * 2 + 1, mid, r, ql, qr, edge)

    def dfs(self, idx: int, l: int, r: int, dsu: DSURollback, queries: List[Tuple[str, ...]], answers: List[int], k: int) -> None:
        snap = dsu.save()
        for (u, v, w) in self.tree[idx]:
            dsu.unite(u, v, w)
        if r - l == 1:
            if l < len(queries) and queries[l][0] == '?':
                if dsu.contradictions > 0:
                    answers.append(0)
                else:
                    # ways = k^(#components)
                    answers.append(pow(k, dsu.components, MOD))
        else:
            mid = (l + r) // 2
            self.dfs(idx * 2, l, mid, dsu, queries, answers, k)
            self.dfs(idx * 2 + 1, mid, r, dsu, queries, answers, k)
        dsu.rollback(snap)


def solve() -> None:
    n, k, q, ops = read_input()
    if q == 0:
        return
    # Map addition-id -> (u, v, w, start_time)
    add_info: List[Tuple[int, int, int, int]] = [(-1, -1, -1, -1)]  # 1-based index placeholder
    id_to_start: dict[int, int] = {}
    id_to_edge: dict[int, Tuple[int, int, int]] = {}
    # Record intervals for each addition id
    intervals: List[Tuple[int, int, Tuple[int, int, int]]] = []

    # We'll store the ops again but aligned to time indices [0..q):
    queries_aligned: List[Tuple[str, ...]] = []
    add_seq_number = 0
    for t, op in enumerate(ops):
        if op[0] == '+':
            _, su, sv, sw, sid = op
            u = int(su)
            v = int(sv)
            w = int(sw)
            idx = int(sid)
            id_to_start[idx] = t
            id_to_edge[idx] = (u, v, w)
            add_info.append((u, v, w, t))
            queries_aligned.append(op)
            add_seq_number += 1
        elif op[0] == '-':
            _, sidx = op
            idx = int(sidx)
            st = id_to_start.pop(idx)
            u, v, w = id_to_edge[idx]
            intervals.append((st, t, (u, v, w)))
            queries_aligned.append(op)
        elif op[0] == '?':
            queries_aligned.append(op)
        else:
            raise ValueError('Unknown op in alignment')

    # Remaining active additions last until q
    for idx, st in id_to_start.items():
        u, v, w = id_to_edge[idx]
        intervals.append((st, q, (u, v, w)))

    seg = SegmentTree(q)
    for l, r, e in intervals:
        seg.add(1, 0, q, l, r, e)

    dsu = DSURollback(n, k)
    answers: List[int] = []
    seg.dfs(1, 0, q, dsu, queries_aligned, answers, k)

    out = '\n'.join(map(str, answers))
    sys.stdout.write(out)

if __name__ == '__main__':
    solve()
