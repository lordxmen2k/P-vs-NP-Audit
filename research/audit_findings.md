# Audit findings

A running record of what we checked, what we found, and what is still open. Every
finding names the evidence. Findings that turn out to be wrong will be struck out
rather than deleted, with the reason.

Status as of 28 November 2026. The artifact audited is pinned by SHA-256; see
`artifact/PROVENANCE.md`.

---

## A. The artifact is clean

**A1.** The two Lean developments contain **969 lines** (597 in `lean/`, 372 in
`paper2/lean/`, excluding the audit files). A scan of all of them finds:

- **0** occurrences of `sorry`
- **0** occurrences of `admit`
- **0** user-declared `axiom`
- **0** uses of `native_decide`
- **0** uses of `implemented_by`, `unsafe`, `opaque`, `skipKernelTC`

The single grep hit is a comment in `lean/PvsNP/Valuation.lean:4` recording that the
proof is by `decide +kernel` and deliberately *not* `native_decide`, so no extra axiom
is introduced.

**A2.** The axiom audit is real and complete. `lean/audit.lean` contains **46**
`#print axioms` lines; `lean/audit.out` contains the matching **46** results, one per
name, and the name sets agree. Every result depends only on `propext`,
`Classical.choice` and `Quot.sound`; one (`Cprime_small`) depends on `propext` alone.
No result depends on anything else.

**A3.** *Reproduction in progress.* `build_lean.sh` installs the pinned toolchain
(`leanprover/lean4:v4.35.0`, as the artifact's own `lean-toolchain` file specifies),
fetches Mathlib `v4.35.0` from the community cache, builds the project and re-runs
the audit, diffing the output against the checked-in transcript. The toolchain is
installed and the 9,031 cache artefacts are downloaded; the build is running.

**A4. The finite checks reproduce exactly.** With Julia 1.11.3, `julia/run_all.jl`
was run from a clean checkout and its output compared with the transcript checked
into the repository.

- **44 checks passed, 0 failed**, in 427.4 seconds. The paper claims "44 checks in a
  few minutes, all of which pass" (Appendix C.2).
- **Our output is identical to the checked-in `julia/run_all.out`, line for line.**
  Not merely the same pass count: the same 44 lines, including the exact counts
  reported inside the checks (185 circuits, 120 circuits, 60 programs, 10,328 cases,
  1,300 cases, 654 partitions, 25,000 sets, 65,535 subsets, and the load figures
  41, 79, 265).
- The breakdown matches Table 7 of the paper exactly: A = 2, B = 2, C = 1, D = 3,
  E = 2, F = 1, G = 15, H = 13, I = 5; total 44.

This is the strongest single result of the audit so far, and it is worth being precise
about what it does and does not say. It says the artifact's finite computational
checks are reproducible and they pass. It does not say the theorems follow; Appendix C
is explicit that "the proofs in the text do not depend on them". The checks are
evidence about the *constants and the finite statements*, not about the theorems, and
the book must not let the reader infer otherwise.

---

## B. What is actually formalised, and what is not

This is the heart of the audit, and the author is explicit about it.

**B1.** The paper says, in Appendix C: *"Two programs accompany the paper. They check
finite statements and constants; the proofs in the text do not depend on them."* And
in C.1: the Lean project *"formalises the combinatorial core of the counting network
and the arithmetic of the proofs."*

**B2.** What the Lean covers, by file:

| File | What it proves | Result |
|---|---|---|
| `Circuit.lean` | Lemma 9.2 (correctness of the contraction); equality trees along a path | 9 |
| `Blocks.lean` | block ranges, partial sums, decoding at the root, the edge bounds 6W+6 ≤ 11s and 22s | 7 |
| `GT.lean` | the matrix [x ≥ y] has determinant one and full rank over every field | 5 |
| `Valuation.lean` | identity (A.8), the bound ≥ −6Dh, v₂(Φ′(t)) = v₂(Φ′(0)), integrality of W(t+αz), W(0) = I | 7 |
| `Transfer.lean` | the two arithmetic steps of the transfer theorem | 2 |
| `Constants.lean` | every numeric constant of Appendix B and the conditions of Corollary 8.5 | 16 |

**B3.** The central lemma is formalised **in abstracted form**, and the source says so.
The header comment of `lean/PvsNP/Circuit.lean` reads: *"Correctness of the circuit
network (Lemma 'Correctness' of the paper, **abstracted**)."* The Lean statement is
about an arbitrary gate function `G : Fin n → (Fin n → Bool) → Bool` subject to
`DependsOnEarlier`, and proves

> the sum over all assignments to the signals of `[a out = 1] · ∏_j [m ≤ j.val → a j = G j a]`
> equals the number of satisfying inputs,

by an explicit `Finset.card_bij`. That is the correct combinatorial identity. But
the concrete tensor network `N(C)` is built in Section 8 of the paper, and the passage
from that concrete construction to the abstract identity is **prose**. The formal
statement is not the paper's statement; it is the shadow of it.

**B4.** The transfer theorem's arithmetic is formalised; its two hypotheses are not.
`transfer_exponent` (if `0 < η < 1/(12A₁)` then `3A₁η < 1/4`) and
`transfer_membership` (if `n ≥ d^{(1−δ₂)/(δ₂−δ₁)}` then `(dn)^{1−δ₂} ≤ n^{1−δ₁}`)
are genuine Lean proofs, and they are the right two steps. But the transfer rests on

- **Lemma 11.1**, the nondeterministic hierarchy theorem (Zak83), and
- **Lemma 11.2**, the local reduction of Jahanjou–Miles–Viola,

and both are **cited, not proved and not formalised**.

**B5.** No Lean statement corresponds to Theorem B itself. The audit list contains
`counting_const` and `lower_const`, which are arithmetic about constants; there is no
theorem asserting "there is a language W ∈ E^NP such that every circuit in
K(N^{1−δ}, N^{1−δ}) deciding W has more than c(δ)N√log N wires". That theorem is
prose, from the Lemma 11.2 reduction, through the nondeterministic hierarchy, to the
counting algorithm.

**B6.** *This is a correctly labelled limitation, not a concealed gap.* The author
states the scope three times: in Appendix C.1 ("the combinatorial core ... and the
arithmetic of the proofs"), in footnote 6 ("Theorem A uses only its contraction
theorem, whose proof is given in full in Appendix A and checked there step by step"),
and in Section 1.2 ("Section 12 explains why the method stops at √log N and at fan-in
N^{1−δ}, and what each further step would require; **none of these steps would
separate P from NP**"). The book must record it that way. An audit that presents a
correctly labelled scope as a discovery would be doing the author a disservice.

---

## C. Findings in the survey sections

**C1. The §4 census of lower bounds is not current.** Section 4.1 gives the best
general-circuit lower bound for an explicit function as **3.1n − o(n)** [LY22]. That
was improved to **3.5n − o(n)** by Mishra and Santhanam, *An Explicit 3.5n − o(n) Size
Lower Bound against General Boolean Circuits*, ECCC TR26-260, **19 October 2026** —
twenty-four days before the paper's own date of 12 November 2026. The paper does not
cite it. It is the only currency lapse we have found in the survey so far, and it
sits in the section whose stated job is "the circuit lower bounds known today".

**C2. The paper's own headline figures are reproduced consistently** between the
abstract, the theorem statements and the constants proved in `Constants.lean`:
c(δ) = min(δ, 1/2)/(5·10⁶), the time 2^{O(s/(√δ log s))}, and the wire bound
c(δ)N√log N. The Lean proves the arithmetic that produces them
(`counting_const`, `lower_const`, `cor_delta_const`, `cor_kappa_const`, and the rest).

**C3. Section 3 is titled "Three barriers" and then gives four.** The fourth,
**locality** (Section 3.4, after Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam),
is acknowledged in the text as "A fourth, newer observation". A reader looking for
the standard three will not find a fourth wall there.

---

## D. The gap, stated by the author

**D1.** The dimension of the gap is explicit in Section 5.5: *"Williams' method needs
an algorithm whose saving over 2^n is measured against the number n of inputs of
circuits of polynomial size, and the algorithms of [OAI26] are fast only when the
circuit has O(n log n) wires."* The counting algorithm's speedup is measured in
circuit **size** s; the lower bound needs it measured in the number of **variables**
n.

**D2.** Section 12 gives the obstruction as three tied constraints (degree against
labels; levels against packet length; exponent against levels), yielding the
exponent Θ(s/√U) with U ≤ a₀ = O(log(s/Δ)), and says in so many words that
*"Whether a different packing ... or a different algorithm removes the constraint is
open."*

**D3.** Section 12.3 gives the fan-in obstruction: the method reaches fan-in
N^{1−δ} and, at the other end, only log log N for fan-in N/(log N)^K; **between fan-in
N/(log N)^K and fan-in N/K₀ the method gives no superlinear bound at all**.

**D4.** Theorem 12.4 is the one unconditional obstruction, and it is proved without
any unproved statement: some exact gates with weights of fewer than 2^f bits need
degree f/(4 log₃ f) in every tree network. So the way the method encodes a weighted
gate cannot be improved by a better encoding.

---

## E. Open items

- **E1.** Reproduce the axiom audit from a clean toolchain (`A3`).
- **E2.** ~~Re-run the 15 Julia checks against the checked-in transcripts.~~
  **DONE — see A4.**
- **E3.** Match every numbered claim in the paper to its Lean counterpart, using
  Appendix Q if the paper has one, and record the claims with no formal counterpart.
- **E4.** Check the paper's survey of the October 2026 results against the primary
  sources: OpenAI's *The Exponential Time Hypothesis is False* and its Lean
  development; Anthropic's *A 2^o(n) Time Algorithm for 3-SAT*; the two VP ≠ VNP
  claims of 23 and 24 November; OpenAI's seven-paper family of 24 November.
- **E5.** The question nobody has written down: **do the 2026 results falsify the
  assumptions on which the paper's conditional theorems rest?** Those assumptions are
  about the *co-nondeterministic* time of MAX-3-SAT; the 2026 results are about fast
  algorithms for *counting* SAT solutions, and both labs claim #ETH false as well as
  ETH false. The new bound 2^{O(n log log n/√log n)} sits far above the
  2^{O(n^{1/2+ε})} threshold the assumptions forbid, so they are not automatically
  falsified — but the ground has moved under them by a measurable amount.
- **E6.** Confirm which version of the paper the preprints v3 and Zenodo v2.0.0
  records actually carry, and record the differences, since the audit is pinned to the
  PDF with SHA-256 `4e4da48d…`.
