### Solution Overview

We maintain variables `x_1..x_n` in `Z_k` and constraints of the form `x_u − x_v ≡ w (mod k)`. Each connected component of the constraint graph has 1 degree of freedom (its global shift), so if all constraints are consistent the number of assignments is `k^(#components)`. A contradiction makes the answer `0`.

The challenge is that constraints are added and removed. We answer queries online by processing operations offline on a segment tree over time with a DSU that supports rollback and stores modular potentials.

### Key Ideas
- Store at each node of a segment tree over time the set of constraints active throughout that interval.
- DFS over the tree: when entering a node, apply its edges to a DSU-with-rollback; when leaving, rollback to the saved snapshot.
- DSU stores for each node a `potential[v] = x_v − x_parent[v] (mod k)`. The root of a component has potential `0`. `find(root_with_potential)` accumulates the relative potential to the root.
- To merge components with an edge `x_u − x_v ≡ w (mod k)`, let `ru, pu` be root and potential of `u`, `rv, pv` for `v`. If `ru == rv`, check consistency `(pu − pv) ≡ w (mod k)`; otherwise attach smaller to larger and set `potential[child_root]` to maintain the equation.
- Maintain a counter of contradictions; if it is nonzero at a time leaf, answer is `0`.

### Correctness Sketch
- In any DSU state, the potentials ensure that for any pair of nodes, the implied difference along the DSU forest equals the sum of stored potentials on the path, matching the corresponding `x_u − x_v` in `Z_k`.
- Merging distinct roots adds exactly one constraint between components and thus reduces degrees of freedom by one; merging within a component either confirms a cycle's consistency or detects a contradiction.
- Segment tree over time ensures every active edge is applied in precisely those time intervals where it is active. Rollback returns the DSU to the exact state prior to entering an interval.
- Therefore, at any query time `t`, if no contradiction exists the number of assignments equals `k^(#components)`; otherwise `0`.

### Complexity
- Each constraint is added to `O(log q)` segment nodes.
- Each union/rollback is `amortized O(α(n))`.
- Total time `O((n + q) log q)`, memory `O(n + q)`.

### Implementation Notes
- Work modulo `k` inside DSU; the answer is modulo `998244353`.
- Carefully set `potential[child_root]` when uniting: for `x_u − x_v ≡ w`, if `ru` is parent after merge,
  `potential[rv] = −w + pu − pv (mod k)`; if roles swap, negate `w` accordingly.
- Track `components` and a `contradictions` counter for quick query answers.