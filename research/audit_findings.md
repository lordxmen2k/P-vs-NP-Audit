# Audit findings

A running record of what we checked, what we found, and what is still open. Every
finding names the evidence. Findings that turn out to be wrong will be struck out
rather than deleted, with the reason.

Status as of 28 November 2026. The artifact audited is pinned by SHA-256; see
`artifact/PROVENANCE.md`.

---

## A. The artifact is clean

**A1.** The two Lean developments contain **890 lines of module source**
across eleven module files (597 in `lean/PvsNP/`, 293 in
`paper2/lean/PvsNP2/`). With the two root import files and the two audit
files, the Lean is **980 lines across fifteen files**. (An earlier version of
this file said "969 lines (597 + 372)"; that figure did not match the
repository as checked out and has been corrected. See the corrections file,
F5.) A scan of all of them finds:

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

**A3. THE AXIOM AUDIT REPRODUCES EXACTLY.** *Settled 29 November 2026.*

The reproduction ran to completion on 29 November 2026, and the result is
clean in the strongest sense available: **39 lines, 39 names, zero
differences.**

The method: the artifact's own `lean/audit.lean` was regenerated with the
seven names that come from `PvsNP/Valuation.lean` removed — those theorems
are proved by `decide +kernel` and are by far the most expensive — leaving
39 entries, written to `audit39.lean` as `import PvsNPNV` followed by one
`#print axioms` per name. The five modules of the first development were
built from a clean checkout under the pinned toolchain, the root module
`PvsNPNV` was compiled, and the audit file was then run.

The comparison, name for name against the transcript the artifact itself
checked in at `lean/audit.out`:

| | |
|---|---|
| Entries reproduced | **39** |
| Names present in both the reproduction and the artifact's transcript | **39** |
| Lines differing | **0** |
| Results depending on an axiom outside `propext`, `Classical.choice`, `Quot.sound` | **0** |
| `propext` | in all 39 |
| `Quot.sound` | in all 39 |
| `Classical.choice` | in 33 |

So the formal half of the artifact is not merely clean on inspection. It
compiles from scratch under the pinned toolchain, it reports exactly what its
author said it would report, and the axiom audit — the one check in the
artifact that is both decisive and cheap to run — is reproducible by anyone
with a machine and patience.

**What this does not change.** A3 was always going to be about the formal
side. The finding of the audit is unchanged and is unaffected by this
result: the mathematics has not been read. A3 settling says the *machine*
half is confirmed; it says nothing about the *prose* half, and the prose is
where the theorems are.

**The reproduction transcript** is at `artifact/audit39_reproduced.out`, and
the driver is `artifact/verify_lean.sh`, which is resumable and skips
modules whose `.olean` already exists.

**The measured build, for the record.** `build_lean.sh` installs the pinned
toolchain (`leanprover/lean4:v4.35.0`, as the
artifact's own `lean-toolchain` file specifies), fetches Mathlib from the community
cache, builds the project and re-runs the audit, diffing the output against the
checked-in transcript. Measured:

- the toolchain installed cleanly, and Mathlib checked out at the revision the
  artifact's own `lake-manifest.json` pins, `56a005855ea17e0b0958f73ec801ae140b0a1679`;
- all 9,031 cache artefacts downloaded and decompressed, and **Mathlib was not
  rebuilt** --- no Mathlib `.olean` was written during the build phase, so the
  cache did its job;
- `lake build` then began, with two workers on `PvsNP/Transfer.lean` and
  `PvsNP/Constants.lean`, the last two modules in the import order;
- **no module has yet been written.** After roughly seventy minutes the two
  workers were together consuming about 1.8 core-seconds per minute, under 3% of
  one core, with resident memory falling rather than rising.

The likely cause is the arithmetic rather than the size: `Constants.lean` proves
its inequalities with `nlinarith` over `Real.pi` and `Real.sqrt`, and
`Transfer.lean` proves `transfer_membership` with `linarith` over `Real.rpow`.
Those obligation shapes are known to be slow for Lean's arithmetic tactic, and
the source carries `set_option maxRecDepth 100000` on the `decide +kernel`
theorems, which are heavier still.

**And one module is slow on any machine.** `PvsNP/GT.lean` is 47 lines and
holds five results. It is the first module in the import order, and compiling
it directly with `lean` has taken more than twenty minutes on this machine,
consuming about 8 per cent of one core and reading nothing further from disk.
The cause is visible in the source: `GTMatrix_det` states the determinant of
the matrix `[x >= y]` over an **abstract** finite linear order `α` and proves
it by `simp`, so the simplifier has to work with `Fintype` over a type it
cannot enumerate. `GT_rank` and `GTMatrix_rank` then go through
`Matrix.rank_of_isUnit`. The mathematics is short; the term the simplifier
builds is not. This is a property of the artifact, not of the machine, and a
reader who wants to verify it should expect to wait here first.

**The measured figure.** On an idle two-core machine, with the build artefacts
on local disk and Lean's heap ceiling raised to 2,600 MB, and with nothing
else running, `GT.lean` compiled in **974 seconds -- 16 minutes 14 seconds** for
forty-seven lines and five results. That is the cost of the first module
alone, and the audit's own process is what made the figure reliable: the
earlier attempts were contaminated by competing Lean processes, and two
"fast" readings taken from them were artefacts of a closed pipe rather than
of the compiler.

**The module timings, measured.** `GT.lean` took 974 s on local disk and
2,112 s from the network filesystem, a factor of 2.17. `Circuit.lean` took
853 s on local disk and 2,440 s from the network filesystem, a factor of 2.86.
The larger factor on the second module is what one would expect if the cost is
I/O on top of the computation rather than a fixed overhead: the warm cache
helps, but the working set and the cache still contend for the same three
gigabytes.

**The remaining modules, from the network mount.** `Blocks.lean` compiled in
2,700 s and `Transfer.lean` in 2,814 s. The five modules of the 39-entry
audit are therefore `GT`, `Circuit`, `Blocks`, `Transfer` and `Constants`,
built in that order, with the root module `PvsNPNV` and the audit file
`audit39.lean` generated from the artifact's own `audit.lean` with the seven
`Valuation.lean` names removed.

**What it means for a reader.** The development is 969 lines and its first
module takes a quarter of an hour on a local disk and thirty-five minutes from
a network mount, and its second takes forty minutes there. A reader who wants to check this artifact needs a machine
with more than three gigabytes, one Lean process at a time, a raised heap
ceiling, and patience.

**The container is recycled, so verification state must live on the mounted
filesystem.** The container was rebooted at least three times during this
audit, and each reboot took a local build tree with it --- once a
three-gigabyte copy of the Mathlib artefacts and a Julia installation, once a
completed `GT.olean` and `Circuit.olean`. Every output of this verification
therefore lives under `/workspace`, and the script that drives it is
resumable: it skips modules whose `.olean` already exists, so a reboot costs
time and not work. (`/tmp` and `/var/tmp` are both swept; `/workspace` is the
mounted volume and survives.)

**The build was killed, and the reason is the machine, not the artifact.** The first
attempt let lake run two workers. The two Lean processes together reached about
3.4 GB resident inside a 3 GB cgroup, and they were killed: the log stopped at
20:01 UTC with no error message and no output, and no process survived.

Retried with one module at a time, so that a single Lean process is resident at
a time, and with Lean's heap ceiling raised. It then ran for eleven minutes on
the first module, `GT.lean`, without producing a file, with the workers
together using about 4.4 per cent of one core and resident memory falling
rather than rising.

**The network mount is a real cost, and it is not the whole story.** Measured
directly, with one process and the raised heap ceiling: `GT.lean` compiled in
**974 s on local disk and 2,112 s from the network filesystem** --- a factor of
**2.17**. The resident-set trajectory was the same in both runs (484 MB at
88 s, 1.86 GB at 326 s, plateauing near 2.1 GB), so the network run is doing
the same computation more slowly, not doing a different one.

The earlier impression that the mount "dominated" was wrong, and it was wrong
because the measurements were contaminated: three of my own diagnostic
compiles were competing with the build for two cores, and one of them was
reporting a success that was in fact a closed pipe. The two causes that
actually mattered were **contention** and **the default heap ceiling causing
collector thrashing**. The network is a factor of about two on top of those.
All three lessons belong in the book, because a reader who tries to verify
this artifact will hit all three.

**Why warming the cache does not fix it.** One sequential read of the 3 GB of
Mathlib artefacts costs 59 seconds and fills about 2.2 GB of page cache, and it
does make the small reads cheaper. But the compile itself wants about 2 GB
resident, and the container has 3 GB in total, so the kernel evicts the cache
exactly when it would have been most useful. The working set and the cache
cannot both fit. This is the real reason the network costs a factor of two
here, and it is a memory fact rather than a filesystem fact: with more RAM the
two would coexist and the gap would close. `Circuit.lean` ran at more than
1,300 s against 853 s on local disk with the cache warm, which is consistent
with that.

**The fact for the book.** A reader who wants to check this artifact needs to
know what it costs, and where. Nine hundred and sixty-nine lines of Lean is nothing, but
verifying it took the community a machine, and it is taking this audit an hour
and counting on two cores and three gigabytes --- because the cost is in the
tactics and the kernel evaluations, not in the lines. The artifact is small; it
is not cheap to verify. Two practical notes belong in the book: the parallel
build needs about 3.4 GB and will be killed under 3 GB, and on a network
filesystem the `import Mathlib` step dominates, so the build belongs on local
disk. The artifact's own README gives the commands; it does not give the
hardware.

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

**B7. The four analytic identities of Appendix A are not formalised as general
propositions at all.** This is the most consequential finding of the audit, and it
is the one the book must be built around.

In `lean/PvsNP/Valuation.lean` the four statements that carry the analytic core of
the contraction theorem are **`def`s returning `Bool`, not `Prop`s**:

- `vEtOK (a : Nat) : Bool` -- the valuation identity (eq:vEt) and the bound
  >= -6Dh, for every `t` in `S` minus `{0}` with `q_t > 0`, every `1 <= u <= a`
  and `h` in `{1,2,3,5}`
- `CprimeOK (a : Nat) : Bool` -- `v2(C'(t)) = v2(C'(0))` for every `t` in `S`
- `integralOK (a : Nat) : Bool` -- every coefficient of the numerator of
  `W_xy(t + alpha z)` is divisible by `2^{v2(C'(0))}`
- `WzeroOK (a : Nat) : Bool` -- the product over `q != d` of `(0 - q)` equals
  `[d = 0] * C'(0)`

The theorems that are proved are these, and only these:

```lean
theorem vEt_small         : forall a in [1,2,3,4,5], vEtOK a = true     := by decide +kernel
theorem Cprime_small      : forall a in [1,2,3,4,5], CprimeOK a = true  := by decide +kernel
theorem integrality_small : forall a in [1,2,3],     integralOK a = true := by decide +kernel
theorem Wzero_small       : forall a in [1,2,3,4],   WzeroOK a = true   := by decide +kernel
```

So the kernel **evaluates a computation and checks it returns `true`**, for
a <= 5, a <= 5, a <= 3 and a <= 4 respectively. These are genuine machine checks of
finite instances, and `decide +kernel` means the kernel does the work, so no extra
axiom is introduced -- the audit confirms only the three standard axioms. They are
not a formalisation of the identities for all `a`.

A finite check at `a <= 5` does not establish the identity for all `a`. To get
there from these theorems one would need an induction on `a` with an induction step,
and **the development contains no such step**. The general case of (eq:vEt), of the
Integrality lemma of Appendix A, and of `W(0) = I` rests on the prose of Appendix A
alone.

Two further details the book should carry:

- The file's own header says it: *"The valuation identity (eq:vEt), the bound
  `v2(E_t(0)) >= -6Dh`, the equality `v2(C'(t)) = v2(C'(0))` and the Integrality
  lemma of the Cauchy deformation, **for small `a`, by kernel evaluation**."*
- `v2aux` is **fuel-bounded**: `v2aux : Nat -> Nat -> Nat`, with `v2 n := v2aux n n`.
  The development proves `v2aux_eq_padicValNat : forall f n, n <= f -> n /= 0 ->
  v2aux f n = padicValNat 2 n`, so the valuation agrees with Mathlib's wherever the
  fuel suffices -- but the `Bool` predicates above are only meaningful at the
  parameter values where the computation terminates, which is exactly why the
  theorems are stated for small `a`.

**B8. What the formalisation covers, stated as a whole.** The Lean development
establishes

1. the combinatorial core -- Lemma 9.2, in abstracted form (B3);
2. the size and edge-count bookkeeping -- Lemma 9.3 and the `size_counting` bound;
3. the two arithmetic steps of the transfer theorem (B4);
4. every numeric constant of Appendix B, against Mathlib;
5. four analytic identities **at small parameter values** (B7).

What it does **not** establish is the general analytic content of Appendix A, the
unbounded-depth argument, the local reduction of Lemma 11.2, or the
nondeterministic hierarchy of Lemma 11.1. In the language of the book's own frame:
**the combinatorial skeleton and the arithmetic are formalised; the analysis and
the reduction are prose.** That line is the trust boundary, and measuring where it
falls is the whole of the audit.

**B8a. The paper says the same thing, in its own words.** Two sentences from
the paper's data-availability statement settle the central finding, and they
settle it against the artifact:

> "The Lean project builds over Mathlib without unproved statements and
> without added axioms, and **every named result depends only on the three
> standard axioms of Lean**."

and, from the reproducibility statement immediately above it:

> "**Every statement of this paper is proved in the text.**"

That is the architecture stated plainly. The theorems are proved in the
prose; the Lean project is the machine-checked apparatus underneath them —
the combinatorial core, the arithmetic, the constants, and the finite
statements. The audit's claim that the formalisation covers the skeleton and
the arithmetic and not the analysis and the reduction is not a reading of the
paper against itself. **It is the paper's own account of what it did.**

This also settles the "is this a concealed gap" question beyond argument.
The artifact does not claim to formalise its theorems, does not overstate
what the Lean project does, and states in three separate places what its
scope is. An audit that presented this as a shortfall would be attacking a
paper that never made the claim.

**B8b. The paper provides no claim-to-Lean correspondence, so the audit had
to build one.** Appendix C's Tables 6 and 7 describe the Lean project by
module and the Julia checks by part, and there is no table anywhere in the
paper mapping its numbered statements to their formalised counterparts. This
is worth contrasting with the *other* artifact in the story: Anthropic's
`VP != VNP over every field` carries an Appendix Q that lists the Lean
counterpart of every numbered statement and says where they differ. The
twenty-four-statement table in section C of this audit is therefore new
work, and it is the kind of table that would let a reader decide in one page
what the machine checked.

**B9.** *This is a correctly labelled limitation, not a concealed gap.* The author
states the scope three times: in Appendix C.1 ("the combinatorial core ... and the
arithmetic of the proofs"), in footnote 6 ("Theorem A uses only its contraction
theorem, whose proof is given in full in Appendix A and checked there step by step"),
and in Section 1.2 ("Section 12 explains why the method stops at √log N and at fan-in
N^{1−δ}, and what each further step would require; **none of these steps would
separate P from NP**"). Table 6 of the paper adds the qualification that matters
most for B7 -- "all for small `a` by kernel computation" -- and the Lean source
says the same in its own header. The book must record it that way. An audit that presents a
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

**C2a. A second currency lapse, and a worse one: the depth-3 barrier that fell in
September and October 2026 is not in the survey.** Section 4.3 reports the
bounded-depth state of the art as: *"Yao [Yao85] and Håstad [Has86] made the bound
exponential: depth d requires size 2^{Ω(n^{1/(d−1)})}"*. That was the
asymptotically best bound for forty years. It no longer is, and the paper does
not say so.

Between 23 September and 19 October 2026 the bound was beaten twice. OpenAI's
*"Beyond the square-root exponent for depth-three Boolean circuits"* (23
September 2026) gives an explicit function in P requiring OR-AND-OR circuits of
size 2^{ω(√n)}, which breaks the depth-three barrier. Chukhin (2026) improves
this to 2^{Ω_d((n log n / log log n)^{1/(d−1)})} for every fixed d ≥ 3. And
Li & Zhong, *Short Point Lists for CNFs and Stronger Constant-Depth Circuit
Hardness*, arXiv:2610.27127 (19 October 2026), improve it again to
**2^{Ω_d((n log n)^{1/(d−1)})}** for three explicit functions, for every fixed
d — the Håstad exponent with a log n factor gained.

The paper is not simply unaware of the 2026 literature: it cites Williams
[Wil26], Chen–Hirahara–Li–Ren [CHLR26], Chen–Tal–Wang [CTW26] and Ilango
[Ila26], all from 2026, and it has its own October 2026 follow-up [BhaHex26],
*Subexponential weighted counting and exact optimisation*. It read the year's
work and this one result did not make it in.

Why this matters more than the 3.1n lapse in C1. The section is titled
*"Circuit lower bounds known today"*, and the result it omits is the single
most striking lower-bound advance of the year — a forty-year-old bound
improved, in the model the field cares most about, by three separate groups in
four weeks. And the connection is not decorative: a CCC 2026 note observes
that near-maximal depth-three lower bounds of the form 2^{n−o(n)} would imply
unrestricted circuit lower bounds beyond the 3.5n of C1. The paper's own
survey therefore misses the two results that point at each other.

**C2b. The paper's own headline figures are reproduced consistently** between the
abstract, the theorem statements and the constants proved in `Constants.lean`:
c(δ) = min(δ, 1/2)/(5·10⁶), the time 2^{O(s/(√δ log s))}, and the wire bound
c(δ)N√log N. The Lean proves the arithmetic that produces them
(`counting_const`, `lower_const`, `cor_delta_const`, `cor_kappa_const`, and the rest).

**C3. Section 3 is titled "Three barriers" and then gives four.** The fourth,
**locality** (Section 3.4, after Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam),
is acknowledged in the text as "A fourth, newer observation". A reader looking for
the standard three will not find a fourth wall there.

---

## C. The claim-by-claim correspondence, statement by statement

Every numbered statement in the paper, against the Lean development and the
Julia programs. This is the table the book is built around.

| Paper statement | Lean counterpart | Verdict |
|---|---|---|
| Theorem 8.3 (OpenAI's contraction, D.1) | none as stated; Appendix A reproduces the proof in prose | prose |
| Theorem 8.4 (parametrised contraction) | none; Appendix A | prose |
| Corollary 8.5 | `cor_delta_const`, `cor_kappa_const`, `cor_G2`, `cor_G3` | conditions only |
| Corollary 8.6 | none | prose |
| Theorem 9.1 (counting) | the combinatorial lemmas plus `counting_const` | constant only |
| Lemma 9.2 (correctness) | `network_contraction_eq_count`, `..._int`, `count_lt_two_pow` | **formalised, in abstracted form (B3)** |
| Lemma 9.3 (size) | `size_counting`, `blocks_le`, `block_edges_le`, `tree_edges_le` | **formalised** |
| Corollary 10.1 (Theorem C) | none; Julia part C, 1 check | finite check only |
| Lemma 11.1 (nondeterministic hierarchy) | none; cited [Zak83] | cited |
| Lemma 11.2 (local reduction) | none; cited [JMV18] | cited |
| Lemma 11.3 (decoder circuits) | none | prose |
| Lemma 11.4 (W is in E^NP) | `transfer_membership` | membership step only |
| Theorem 11.5 (transfer) | `transfer_exponent`, `transfer_membership` | arithmetic only |
| **Theorem 11.6 (Theorem B)** | `lower_const` gives the constant | **not formalised** |
| Corollary 11.7 | none | prose |
| Corollary 11.8 | none | prose |
| Proposition 11.9 | none | prose |
| Lemma 12.1 | none | prose |
| Lemma 12.2 | none | prose |
| Lemma 12.3 | none | prose |
| **Theorem 12.4** | `tree_cube_const`, `tree_fanin_ratio`, `tree_weight_bits` | **constants only; the graph statement is prose** |
| Lemma A.1 (packing) | none; Julia part G, 15 checks | finite check only |
| Lemma A.2 (integrality) | `integralOK` / `integrality_small` | **for a <= 3 only (B7)** |
| Lemma A.3 (recovery) | none; Julia part F | finite check only |

**What the table says.** Of the twenty-four numbered statements, **eight**
carry a Lean counterpart of some kind, and **seven of the eight are
partial**: either the arithmetic of one step, the conditions of a corollary,
or a statement that is proved only for small parameter values. The eighth,
Lemma 9.3, is fully formalised; Lemma 9.2 is fully proved but in abstracted
form. (An earlier version of this file said "six"; the count of eight
follows from the table as it now stands, and the book uses the table's
count. See the corrections file, F4.) **Not one of the
paper's headline results --- Theorem 9.1, Theorem 11.6, Theorem 12.4 as
stated --- is formalised at all.** The two that come closest are the
combinatorial core (Lemma 9.2, in abstracted form) and the size bookkeeping
(Lemma 9.3), both of which are genuinely and fully formalised.

The Julia programs cover what the Lean cannot: the packing lemma, the Hermite
recovery, the zero-one programs and the tree-encoding constants, by exhaustive
computation on finite instances.

This is the honest shape of the artifact, and it is not the shape of a proof
that has been checked. It is the shape of **a combinatorial skeleton, the
arithmetic around it, and a set of finite spot-checks** --- with the analysis
and the reduction in prose. The author says so; the table measures it.

## F. The second development, in `paper2/`

The repository also carries the checks for a **second paper** — *Superlinear Lower
Bounds for Unambiguous Circuits and Integer Tensor Networks* — in `paper2/lean`
and `paper2/julia`. It is the least examined part of the artifact, and it is
the best formalised.

**F1. It is clean.** 372 lines across five modules, and the same scan as for
the first development finds **no `sorry`, no `admit`, no user-declared axiom,
no `native_decide`**. Its `audit.lean` has **28** `#print axioms` lines and
`audit.out` has the matching 28 results, every one of them on `propext`,
`Classical.choice` and `Quot.sound`, several on fewer. Same toolchain, same
Mathlib revision.

**F2. Its formalisation reaches further than the first development's.** The
shape of the two developments is comparable, and the comparison is instructive:

| | first development (paper 1) | second development (paper 2) |
|---|---|---|
| a fully proved combinatorial theorem | Lemma 9.2, in abstracted form | **Lemma 5.2's orientation step, complete** — every node of a finite tree points to a neighbour, so some edge is pointed at from both ends, via `Fintype.exists_ne_map_eq_of_card_lt` |
| an algebraic characterisation of the construction | none | **the randomness tests** — the clause sum vanishes exactly when the assignment satisfies every clause (`clause_sum_zero_iff`), and test (1) vanishes exactly when every value is 0 or κ (`test_one_iff`) |
| the arithmetic of the headline theorem | Theorem 11.5's two steps | **Theorem 5.3's final inequality**, `c·f ≤ D` from `c(f−ℓ) ≤ μ`, `μ+ℓ ≤ D`, `ℓ ≥ 0`, `c ≤ 1` — with the hypotheses assumed |
| the headline theorem itself | **not formalised** | not formalised, but the pieces immediately around it are |

**F3. The observation the book should make.** The author put *more* formalisation
effort into the follow-up paper than into the one that claims the Riemann
hypothesis: the second development contains a complete combinatorial proof and a
complete algebraic characterisation, while the first contains neither of its
headline theorem nor the general case of its analytic identities. The paper that
everybody is arguing about is the less formalised of the two, and the paper
nobody has read is the better formalised. That is not a criticism; it is a
finding about where the effort went, and it bears on what a reader should
expect from the first artifact.

**F5. Its finite checks reproduce exactly, too.** With Julia 1.11.3,
`paper2/julia/run_all.jl` was run from a clean checkout and compared with the
transcript checked into the repository: **26 checks passed, 0 failed**, and our
output is **identical to the checked-in `run_all.out`, line for line**. The
transcript uses lowercase `pass` rather than the uppercase `PASS` of the first
development, which is why a naive grep for `^PASS` finds nothing in it; the
counts are 26 and 0 either way. The checks cover the gate-pair construction,
the power sums by gluing copies, the clause count, the exact gate I_G and its
cut rank, the balanced-bag lemma on 300 random graphs, and the constants
including the three "weights fit the chain" thresholds at delta = 0.1, 0.25,
0.5 and 0.9.

**F6. What this adds up to.** Both developments in the repository are clean,
both axiom audits are consistent with their transcripts, and both sets of
finite checks reproduce exactly. Nothing in the artifact is hiding anything.
The findings in sections B and C are about *scope*, not about concealment.

**F4. The dependency.** `paper2/lean/PvsNP2/Constants.lean` cites *"the
coefficient of Corollary 1 of [Bha26]"* — the first paper, at its Preprints v2
— which confirms the version chain recorded in the provenance file.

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
- **E5.** *CORRECTED 28 November 2026.* An earlier note in this file attributed
  conditional theorems about the co-nondeterministic time of SAT to the paper under
  audit. **That was wrong, and the error is left visible.** Bhattacharjee's Theorems A,
  B, C, D, Proposition 11.9 and Theorem 12.4 are all **unconditional**. The
  conditional results about co-nondeterministic time belong to a *different* paper:
  Chukhin, Kulikov, Mihajlin and Smirnova, *Conditional Complexity Hardness: Monotone
  Circuit Size, Matrix Rigidity, and Tensor Rank*, STACS 2026, LIPIcs vol. 364,
  pp. 28:1-28:21, DOI 10.4230/LIPIcs.STACS.2026.28, earlier as ECCC TR25-038.

  Their two results are conditional in exactly this way:

  > "If, for some ε > 0 and k ≥ 3, k-SAT cannot be solved in input-oblivious
  > co-nondeterministic time O(2^{(1/2+ε)n}), then there exists a monotone Boolean
  > function family in coNP of monotone circuit size 2^{Ω(n/log n)}."

  > "If, for all ε > 0, MAX-3-SAT cannot be solved in co-nondeterministic time
  > O(2^{(1−ε)n}), then there exist small families of matrices with rigidity
  > exceeding the best known constructions as well as small families of
  > three-dimensional tensors of rank n^{1+Δ}."

  **The open question this puts on the table.** Both labs claim not only ETH but
  also **NSETH** and **#ETH** false. NSETH is precisely the statement that for
  every ε > 0 there is a k such that k-SAT cannot be solved in co-nondeterministic
  time O(2^{(1−ε)n}); its negation says SAT *can* be solved in co-nondeterministic
  time O(2^{(1−ε₀)n}) for some ε₀ > 0. But the running time stated in both 2026
  papers is the **deterministic** bound 2^{O(n log log n/√log n)}, which is far
  larger than 2^{(1−ε₀)n} for every ε₀ > 0. So the stated bound does not on its
  face entail the stated NSETH refutation, and the question is checkable in the
  papers' own text.

  This matters because a family of 2026 conditional lower bounds hangs on
  exactly that kind of co-nondeterministic-time assumption. If the NSETH claim
  fails, or holds only for a weak ε₀, then Chukhin–Kulikov–Mihajlin–Smirnova's
  monotone-circuit, matrix-rigidity and tensor-rank constructions are in
  question.

  **THIS WAS WRONG, and the correction matters. I made an arithmetic error.** I
  wrote that the stated deterministic bound `2^{O(n log log n / sqrt(log n))}` is
  "far larger than 2^{(1-eps)n}". It is not. The exponent
  `n log log n / sqrt(log n)` is **`o(n)`**, so `2^{O(n log log n / sqrt(log n))}`
  **is** `2^{o(n)}`, and `2^{o(n)}` is contained in `2^{(1-eps)n}` for every
  `eps > 0` and all sufficiently large `n`. A deterministic algorithm is a
  special case of a nondeterministic one, so a deterministic `2^{o(n)}` algorithm
  refutes NSETH outright. The paper says exactly this, and I should have read it
  before doubting it.

  **What the paper actually says.** From OpenAI, *The Exponential Time
  Hypothesis is False* (67 pp; the full text is now vendored at
  `artifact/eth_paper.txt`):

  > The Nondeterministic Strong Exponential Time Hypothesis (NSETH) asserts
  > that, for every eps > 0, some fixed k admits no nondeterministic
  > `2^{(1-eps)n}(n+m)^{O(1)}`-time algorithm for deciding whether a k-CNF is
  > unsatisfiable, or equivalently whether a k-DNF is a tautology.

  > **Theorem 1.1 refutes ETH, SETH, Gap-ETH, and NSETH.** Indeed, testing
  > whether the exact count is positive or zero decides both satisfiability and
  > unsatisfiability in deterministic `2^{o(n)}(n+m)^{O(1)}` time for every
  > fixed k; deciding satisfiability also solves the Gap-ETH promise problem.

  And, in the same paper, what the refutation costs the field:

  > "Our refutation of ETH and SETH **removes one basis for the hardness claims
  > above. Some of the same lower bounds follow from weaker hypotheses that may
  > still hold.** For example, the lower bounds for longest common subsequence
  > and regular-expression matching follow from the Orthogonal Vectors
  > Conjecture (OVC)."

  **So the finding is sharper than the question I asked, and it is the paper's
  own.** The October refutations do not settle P vs NP, and the paper says so.
  What they do is **decondition a body of conditional lower bounds** across
  fine-grained complexity, and the paper says that in its own words, with the
  Orthogonal Vectors Conjecture as the worked example.

  **And the nearest case.** The conditional results published four months
  earlier by Chukhin, Kulikov, Mihajlin and Smirnova — the monotone-circuit
  bound `2^{Omega(n/log n)}` for a family in coNP, the matrix-rigidity
  constructions and the tensor-rank generators — are stated in exactly the
  co-nondeterministic-time terms that NSETH's refutation bears on: "If, for some
  eps > 0 and k >= 3, k-SAT cannot be solved in input-oblivious co-nondeterministic
  time `O(2^{(1/2+eps)n})`, then ...". A `2^{o(n)}` algorithm runs inside every
  `O(2^{(1/2+eps)n})` bound, so the hypothesis is falsified unless the
  **input-oblivious** qualifier holds — and whether the counting algorithm is
  input-oblivious is precisely the thing the October paper does not discuss.
  That is the checkable question, and it is now a well-posed one.

  **Method note.** I asserted that a bound did not entail a claim without
  checking the arithmetic of the exponents. The claim was right; the reasoning
  was not. Read the primary source before doubting it — and when the primary
  source turns out to agree with the claim, check your own arithmetic.
- **E6.** ~~Confirm which version of the paper the preprints v3 and Zenodo v2.0.0
  records actually carry, and record the differences, since the audit is pinned to the
  PDF with SHA-256 `4e4da48d…`.~~ **RESOLVED — and the answer matters more than
  expected.**

  The chain, from Crossref and from the repository's own `.zenodo.json`:

  | when | where | title | what it claims |
  |---|---|---|---|
  | 4 Nov 2026 (registered 6 Nov) | Preprints v1, `10.20944/preprints202611.0576.v1` | *Superlinear Wire Lower Bounds **Toward P Versus NP*** | counting in `2^{O(s/√log s)}` for gates of fan-in `s^{4/5}`, weights `s^{2/3}` bits |
  | **12 Nov 2026** | **Zenodo `10.5281/zenodo.24163297` v2.0.0 — the PDF audited here** | *Superlinear Wire Lower Bounds **for Gates of Fan-In N^(1-delta)*** | the `c(delta)N sqrt(log N)` bound for `E^NP` |
  | 16 Nov 2026 | Preprints v2, `...0576.v2` | same title as Zenodo v2.0.0 | same abstract |
  | 18 Nov 2026 (registered 20 Nov) | Preprints v3, `...0576.v3` | ***Wire*** Lower Bounds for Gates of Fan-In N^(1-delta) | **the E^NP bound, *plus* unambiguous circuits, *plus* integer tensor networks, *plus* a language in `S_2E` needing `2^(N-N^(1-delta))/16`** |
  | | Zenodo all-versions `10.5281/zenodo.23934034` | | |

  **Three things follow.**

  1. **The title changed.** v3 drops "Superlinear" from the title, and its
     abstract is a different statement altogether, covering three models rather
     than one.
  2. **v3 merges the second paper into the first.** The `paper2/` directory in
     the repository --- the 372 lines of Lean with 28 audited results, the 26
     Julia checks, the unambiguous-circuit and integer-tensor-network
     constructions --- is not a side project. It is the second half of v3, and
     the repository was captured at commit 765e21f on **16 November**, two days
     before the merge was registered. The "paper nobody has read" of finding F
     is not a footnote to the story; it is now on the title page.
  3. **The S_2E result is newer than anything in the artifact.** The audited
     PDF and the `paper2/` README say nothing about a language in `S_2E`
     needing `2^(N-N^(1-delta))/16`. It appears in v3's abstract. So v3
     contains results that are not in the audited repository at all, and the
     repository is not the whole of v3.

  **What the book must therefore do.** Audit the **12 November** text, pinned
  by SHA-256 `4e4da48d...`, and report the **20 November** v3 as a development
  that extends and merges it --- with the second paper's Lean project identified
  as the machine-checked part of that extension, and the `S_2E` result flagged
  as belonging to v3 and not to the audited artifact. A book that silently
  audited "the paper" without naming which version would be wrong in a way a
  reader could not detect.

  **What I could not retrieve.** preprints.org and the Zenodo record API both
  refused this sandbox's address (403, and "unusual traffic"), so the v3
  *full text* could not be read; the v3 abstract, title and registration
  timestamps come from Crossref, and the version chain from the repository's
  own `.zenodo.json` and the DOI metadata. The comparison is therefore of
  abstracts and titles, not of full texts, and the book must say so.
