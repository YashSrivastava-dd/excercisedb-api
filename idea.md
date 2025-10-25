### From concept to problem

I wanted a dynamic constraints problem that forces competitors to combine two advanced techniques: DSU with potentials (for modular differences) and segment tree over time with rollback (for add/remove). Many problems use parity (`k=2`) or distances in trees; I generalized to arbitrary modulus `k` and allowed edge removal while asking for the number of assignments.

### Early ideas (rejected)
- Only parity (`k=2`) constraints: too close to classic bipartite/odd-cycle DSU problems.
- Absolute assignments `x_i ≡ c (mod k)`: reduces to fixing component offsets; makes counting trivial and hides the need for potentials.
- Dynamic XOR-basis queries: neat, but overlaps widely with known CF problems.

### Key insight
For constraints `x_u − x_v ≡ w (mod k)`, each connected component has exactly one degree of freedom. Counting assignments thus reduces to tracking the number of components when consistent, and `0` otherwise. This leads naturally to DSU with stored potentials, plus offline handling of intervals via a segment tree with rollback.

### Why Div1/Div2 level
- Requires grasp of DSU with potentials (not just union-find), which is Div2-D/Div1-C common knowledge but nontrivial.
- Requires rollback DSU and segment tree over time to support deletions, a staple Div1 technique.
- Puts them together with careful modular arithmetic and corner cases (`k` non-prime), raising it into Div1/Div2 territory.