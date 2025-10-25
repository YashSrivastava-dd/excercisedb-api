### Dynamic Modulo Offsets

You are given `n` unknown integers `x_1, x_2, ..., x_n`, each taking values modulo `k` (i.e., in `{0, 1, ..., k-1}`). You will process `q` online operations of three types that add/remove modular difference constraints and query the number of global assignments consistent with all currently active constraints.

- A constraint has the form: `x_u − x_v ≡ w (mod k)`.
- Constraints can be added and later removed by referring to the index of their addition.
- A query asks: how many assignments of all `x_i` satisfy every active constraint, reported modulo `998244353`.

If the active constraints are contradictory, the answer is `0`.

#### Input
- The first line contains three integers `n`, `k`, `q` (`1 ≤ n ≤ 2e5`, `1 ≤ k ≤ 1e9`, `1 ≤ q ≤ 2e5`).
- The next `q` lines describe operations, one per line:
  - `+ u v w` — add the constraint `x_u − x_v ≡ w (mod k)`. This constraint is assigned the next unused positive index starting from `1` (independent of removals). Here `1 ≤ u, v ≤ n`, `0 ≤ w < k`.
  - `- id` — remove the constraint previously added with index `id`. Each added constraint is removed at most once, and only after it was added.
  - `?` — output the number of assignments of `x_1..x_n` modulo `998244353` that satisfy all currently active constraints.

#### Output
- For every `?` operation, print a single integer on its own line.

#### Notes
- All arithmetic over variables is modulo `k`.
- At any time, if the active constraints are consistent, then every connected component of the constraint graph contributes exactly one degree of freedom (the global shift for that component), so the number of solutions equals `k^(#components)`.
- If a contradiction exists in any component (a cycle whose implied offset does not match the sum along the cycle), the number of solutions is `0`.

#### Example
Input
```
3 5 8
+ 1 2 1
?
+ 2 3 2
?
- 1
?
+ 1 3 4
?
```
Output
```
25
5
25
5
```

#### Intended solution (sketch)
Process add/remove intervals offline on a segment tree over time. Maintain a Disjoint Set Union with rollback and stored "potentials" (relative values to parent modulo `k`). Union by size and rollbacks allow `O((n+q) log q)` operations. On visiting a leaf (time `t`), answer `0` if any contradiction has been encountered; otherwise output `k^(components)` modulo `998244353`.