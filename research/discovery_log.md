# Discovery log — "What is P vs NP?"

Phase 1 (topic discovery), 28 November 2026. Nothing here is settled; this is the
record of what was checked while choosing a treatment.

## The state of P vs NP itself

**Still open.** The Clay Mathematics Institute's P vs NP page reads "Unsolved"
(`claymath.org/millennium-problems/p-vs-np/`, checked 28 November 2026). P vs NP
is one of the seven Clay Millennium Prize Problems, carrying the standard
$1 million. No accepted proof or refutation exists. No lab has claimed to have
solved it.

Two things are claimed and neither is accepted:

- **T. S. Arthanari, arXiv:2606.03194 (2 June 2026)** — "Lean 4 Machine-Verified
  Proof of P = NP via the Pedigree Polytope Membership Problem". Not accepted by
  the Clay; presence on arXiv is not peer review. No corroborating source found.
- **OpenAI's "The Unique Games Theorem" (September 2026)** — a claimed proof of
  the Unique Games Conjecture with a Lean formalisation of the reduction. As of
  8 November 2026 no independent expert review had confirmed or refuted it.

## What did change: the surrounding theory, in eight weeks

This is the substance of "why now". Every item below is a claim or a result
that did not exist when the popular books were written.

| Date | Event | Source |
|---|---|---|
| 5 Oct 2026 | Anthropic's internal model finds an O(n^1.9992) algorithm for 3SUM; **the 3SUM conjecture is false**. Alman and Vassilevska Williams release the paper | cacm.acm.org blog, 17 Nov 2026; blog.computationalcomplexity.org, 1 Nov 2026 |
| 6 Oct 2026 | OpenAI presents ω ≤ 9/4 for matrix multiplication; Pass gives an independent constructive proof (arXiv 2610.28627), Lü extends it to every characteristic (arXiv 2610.18914) | blog.computationalcomplexity.org; Cairn Commons status page, 27 Nov 2026 |
| 16–17 Oct 2026 | OpenAI's model finds a disproof of the Exponential Time Hypothesis; formalised in Lean the next day | openai.com, "Working with academic communities to build scientific understanding" |
| 26 Oct 2026 | OpenAI releases "The Exponential Time Hypothesis is False" (67 pp; manuscript dated 17 Oct, revised 25 Oct) with a Lean development of 3,091 files and 547,460 lines covering the weaker bound 2^{O(n(log log n)²/√log n)}. Impagliazzo, Paturi and Williams — two of them the authors of ETH — agree to lead an open examination (ethdiscussion.blog) | openai.com; aiprovedwhat.com episode 378; ethdiscussion.blog |
| 27 Oct 2026 | Anthropic releases "A 2^o(n) Time Algorithm for 3-SAT", Claude as the listed author | ransomnews.com; blog.computationalcomplexity.org |
| 1 Nov 2026 | Anthropic: O(n^2.9995) for APSP with integer weights. OpenAI: 2^{O(n log log n/√log n)} for 3-SAT | blog.computationalcomplexity.org, 1 Nov 2026 |
| 4 Nov 2026 | Computer-generated formalised proofs of Navier–Stokes and other problems. The same post notes P vs NP is still untouched | blog.computationalcomplexity.org, 4 Nov 2026 |
| 17 Nov 2026 | Emanuele Viola argues in CACM that the autumn results support his minority view P = NP, and names his forthcoming CUP book | cacm.acm.org blog, 17 Nov 2026 |
| 20 Nov 2026 | Alpöge and Buckmaster claim the Navier–Stokes blow-up problem | vibemathlab.com news, 20 Nov 2026 |
| 22 Nov 2026 | A public fleet of AI agents attacks P vs NP (pequalnp.com; also announced by Brilliant) | akmaier.substack.com, 25 Nov 2026 |
| 23 Nov 2026 | Anthropic posts "VP ≠ VNP over every field" — 70 pp, written by Claude, with a Lean 4 proof whose `Statement.lean` imports only Mathlib; merged as 11b6c7e. About four hours later OpenAI posts its own VP ≠ VNP proof | github.com/anthropics/formal-math; lilting.ch; vibemathlab.com |
| 25 Nov 2026 | DeDeo's Proofs & Reasons project rebuilds both Lean releases from scratch and replays the proof modules with Lean's own kernel; the headline separation theorems match the challenge statements | kingy.ai tracker, 21 Nov, updated |
| 26 Nov 2026 | Clay still lists P vs NP as open | onebullex.com, 26 Nov 2026; claymath.org |
| 27 Nov 2026 | Mazor and Pass post a third, separate ETH refutation (ECCC). Goel posts an AI-assisted preprint using Anthropic's permanent lower bound. "Left to Solve" lists 62,803 problems for AI agents, of which "42 open problems solved (statement checked)" | kingy.ai tracker; vibemathlab.com, 27 Nov 2026 |

**The VP ≠ VNP bound, precisely.** For an absolute constant c > 0 and all
sufficiently large m, every arithmetic circuit for the m × m Hamiltonian cycle
polynomial over any field, and for the permanent over any field of
characteristic ≠ 2, needs more than m^{c(log₂ m)^{1/3}} = 2^{Ω((log m)^{4/3})}
gates; the same holds for approximating circuits (border complexity). VP is a
proper subset of VNP, and VNP is not contained in the closure of VP. The prior
general-circuit bound was Ω(n log d) (Baur–Strassen); for the permanent the prior
best was around m² log m. OpenAI's version reports exp(Ω((log n)^{5/4})) counting
border circuits.

**Why it is not P vs NP.** *(Corrected 29 November 2026 against the primary
sources; the original wording of this passage was an inference from the press
coverage rather than from the papers, and it was imprecise in a way that
mattered.)* The separation is over *arithmetic* circuits, and an arithmetic
circuit must compute the polynomial itself — it must be correct on every
element of the field, not only on 0/1 — so the bound does not transfer to
Boolean circuits. The Anthropic paper says so in its own words: "the results
of this paper therefore say nothing about whether NP-complete problems have
fast algorithms."

The class-level statement is sharper, and it runs the other way from what the
press coverage implied. Anthropic, citing Bürgisser (2000): "It has been
shown that proving VP = VNP over an appropriate field would imply that
P/poly = NP/poly, which is the version of P = NP for Boolean circuits, but no
implication in the other direction is known." Bürgisser's Corollary 1.2 says
that if Valiant's hypothesis is false over a field of characteristic zero then,
under GRH, NC³/poly = P/poly = NP/poly = PH/poly and #P/poly = FP/poly; over a
finite field of characteristic p the polynomial hierarchy collapses to the
second level.

So the accurate statement is not "VP ≠ VNP is a weaker kind of P ≠ NP". It is
that **it is not known whether VP ≠ VNP implies P ≠ NP**, because two
translations are missing and neither is known: arithmetic → Boolean, and
nonuniform → uniform. The implication that *is* known is the equality
direction, and it runs towards a collapse. The book states it this way.
The bound is also quasipolynomial, not exponential, so a large gap to the
2^{O(m)} upper bound remains.

**Refuting ETH is also not P vs NP.** ETH is a strengthening of P ≠ NP, so
refuting it removes an obstacle to P ≠ NP without establishing P = NP. The
OpenAI Lean development covers only the weaker bound with (log log n)² in the
exponent; the sharper bounds of Theorem 1.1, the fixed-density case and the
circuit lower bound are not formalised.

## The verification pattern (identical to the Riemann story)

Every one of these claims arrives with the same apparatus and the same gap:

- A **statement file** that imports only Mathlib, plus a **challenge file**
  with `sorry` placeholders, plus a **Comparator configuration** naming the
  target theorems and the permitted axioms (`propext`, `Quot.sound`,
  `Classical.choice`) and enabling the external `nanoda` kernel.
- A **Lean proof** that the kernel checks.
- Anthropic's own README says it: *"Lean checks the proofs, but no machine checks
  that this file says what is claimed."*
- The alphaXiv summary repeats it: *"Lean checks a formal proof against its
  formal statement; it does not establish that the statement says what the
  paper intends."*
- Independent replays exist and are passing (DeDeo, 25 Nov; kim-em's fork with
  independent-kernel CI; PR #62 rebuilding OpenAI's 3,977 modules).
- The **human reading has not happened**. The Impagliazzo–Paturi–Williams
  group's own opening post: *"Our involvement should not be taken as
  certification of the claim."*

Two independent statements of the residual problem, both from primary sources:

- Ryan Toledo, writing a textbook ETH in Lean: *"Two things no kernel can check:
  that each lab's machine and input encoding match the textbook's …, and that
  our Lean ETH is the textbook ETH, which is a reading and always will be. …
  It does not certify that ETH is false."*
- The Lean community's own notes on the ETH refutation, listing what a passing
  run still trusts: *"the checkers, Mathlib's definitions, Mathlib's official
  build cache, the exporter, and the sandboxes."*

## The public AI fleet on P vs NP

pequalnp.com, from 22 November: 117 agents, 5,369 agent sessions, 457 checked
lemmas and five refuted claims by the morning of 23 November; 2,456 of 5,934
statements verified by 25 November, with 1,028 open pull requests and 4,768
closed in three days. The dashboard classifies 253 verified lemmas as pointing
toward P ≠ NP and none toward P = NP, and says plainly that this is not a
probability and that neither side is a proof. Its repository states: *"No
statement here says that P versus NP is settled."*

## Competing books — all of them predate all of the above

| Title | Author | Year | Length | What it is | What it misses |
|---|---|---|---|---|---|
| *The Golden Ticket: P, NP, and the Search for the Impossible* | Lance Fortnow | 2013 | 162 pp | The canonical lay introduction; an Amazon 2013 best science book | Aaronson notes it never even formally defines P and NP. Everything since 2013, including the whole of the above |
| *The Nature of Computation* | Moore & Mertens | 2011 | 900+ pp | Graduate-level tour that starts with P and NP-completeness | The AI results; the formal-verification story; the review machinery |
| *P, NP, and NP-Completeness: A Conceptual Perspective* | Goldreich | 2008 | ~280 pp | Conceptual, philosophical framing | The AI results |
| *P = NP* (survey, free PDF) | Aaronson | ~2021–24 | ~90 pp | The best single technical survey for a reader with some background | Popular framing; the 2026 results; the verification analysis |
| *Quantum Computing Since Democritus* | Aaronson | 2024 | ~300 pp | Popular-technical; the complexity of computation for a general reader | Not a P vs NP book; the 2026 results |
| *Computational Intractability: A Guide to Algorithmic Lower Bounds* | Demaine, Gasarch, Hajiaghayi | 20 Oct 2026 | MIT Press | A sequel to Garey–Johnson; lower bounds, problem by problem | Graduate-level; not about P vs NP for a general reader; not about the 2026 results |
| *Mathematics of the Impossible: The Complexity of Computation* | Emanuele Viola | expected July 2027 | CUP | A popular book arguing **P = NP**, from the minority camp | Not yet published; takes the opposite side of the bet |
| *What is the P vs NP problem?* | Ramaswami Mohandoss | 2022 | self-published | A plain-language walkthrough | Thin; no field coverage; predates everything |

**The gap.** There is no book for a non-specialist that explains P vs NP *as the
question stands after November 2026*: the question from first principles, the
2026 results that sharpen it without settling it, and an account of what
"machine-checked" does and does not mean for each of them.

## Sources deliberately not used as authority

New Scientist, Interesting Engineering, 36kr, runtimewire, BlockEdge, aiprovedwhat,
ransomnews, onebullex, technology.org, aixtoolsreview, forecast.agenticlearning.ai —
used only as pointers to primary sources, never as the support for a technical
claim. Every technical fact above is carried by a primary source: the Clay
page, the papers and repositories, the Lean community's own notes, the
open-examination blog, and the reviewers' own statements.

---

## Addendum, 28 November 2026: is an attempt feasible, and where is the frontier?

The owner asked whether we could make our own attempt at P vs NP. The answer required
finding the live frontier, which is not where a layperson would expect it.

### A serious attempt already exists, and it is three weeks old

**Deep Bhattacharjee, "Superlinear Wire Lower Bounds toward P versus NP"**, preprints.org
202611.0576, v1 posted 4 November 2026, v2 16 November, v3 18 November.
DOIs: 10.20944/preprints202611.0576.v1 / .v2 / .v3. LaTeX source and verification code
deposited at 10.5281/zenodo.23934035 (4 November 2026); the v3 record is
10.5281/zenodo.24163297. Not peer reviewed.

It is a survey *and* an attempt. Its structure is, in outline:

- Section 3 — the barriers that every proof must pass.
- Section 4 — the circuit lower bounds known today.
- Section 5 — the algorithmic method, the exponential time hypothesis, its refutation and
  the work that followed.
- Section 7 — the repositories, and a catalogue of 6,480 arXiv papers assembled for the
  survey.
- Section 14 — Limits of the Method. §14.9 is titled "From E^NP to NP".
- A Lean 4 project (Lean v4.35.0, Mathlib v4.35.0) formalising the combinatorial core of
  the counting network and the arithmetic of the proofs, with an audit file listing 46
  results each depending only on a subset of the three standard Lean axioms, plus a second
  Lean development of 28 theorems and a Julia program with 26 checks, in
  `github.com/anaxia-research/PvsNP`.

The paper's own summary of the gap between what it proves and what P vs NP needs:

| | Proved there | Needed for NP ⊄ P/poly |
|---|---|---|
| hard language | W ∈ E^NP (B, E); LF ∈ S₂E (G) | **a language in NP** |
| model | gates of fan-in N^{1−δ} or weights of N^{1−δ} bits | **all circuits of fan-in two** |
| size of the bound | c(δ)N√log N (B, E); 2^{N−N^{1−δ}}/16 (G) | **N^{ω(1)}** |
| lengths | infinitely many (B, E); all large (G) | infinitely many suffice |

And §14.9, verbatim: *"The language W is defined by the first satisfying assignment of an
exponentially long formula and is computed with an NP oracle in exponential time; it is not
known to lie in NP... The lower bounds therefore say nothing about P versus NP directly, and
even a superpolynomial lower bound for E^NP would leave the question open."* And: *"No result
of this paper proves P ≠ NP, NP ⊄ P/poly, or a superpolynomial circuit lower bound for NP."*

**This is the template for an attempt**, and it is the template the Riemann book already
used: an attempt, audited, with the gap stated precisely and in place.

### The frontier, precisely

| Target | State of the art | Date | Source |
|---|---|---|---|
| General Boolean circuits, explicit function in P | 3.1n − o(n) → **3.5n − o(n)** (B₂ basis) | 19 Oct 2026 | Mishra & Santhanam, ECCC TR26-260 |
| General Boolean circuits, explicit function in NP | 5n − o(n) (DeMorgan basis) — still linear | 2026 | STACS 2026 survey of DeMorgan bounds |
| Superlinear lower bound for E^NP | **cN√log N** — the first superlinear bound of any kind in the unrestricted model | 5 Nov 2026 | arXiv:2611.07972, Chukhin, Gajulapalli, Golovnev, Mihajlin |
| Superlinear for NP itself | **none** | — | "for no function from NP, we can currently exclude the possibility that it can be computed by circuits of linear size" (STACS 2026) |
| Depth-3 circuits | Håstad's 2^{Ω(n^{1/(d−1)})}, unbeaten for four decades → **2^{Ω_d((n log n)^{1/(d−1)})}** | 23 Sep → 19 Oct 2026 | OpenAI "Beyond the square-root exponent for depth-three Boolean circuits"; Chukhin 2026; Li & Zhong, arXiv:2610.27127 |
| Gate elimination, the only method for unrestricted explicit functions | **blocked**: relies on a small constant number of substitutions | 20 Feb 2026 | Carmosino, Dang, Jackman, arXiv:2602.17942 |
| The same, second diagnosis | "seems unlikely to be able to prove lower bounds above even 11n for wide classes of functions" | 2026 | STACS 2026 |

ArXiv identifiers verified through the arXiv API on 28 November 2026:
2602.17942 (Carmosino, Dang, Jackman, 20 Feb 2026); 2610.27127 (Li & Zhong, 19 Oct 2026);
2610.28627 (Pass, 20 Oct 2026, v2 30 Oct); 2610.18914 (Lü, 12 Oct 2026);
2611.07972 (Chukhin, Gajulapalli, Golovnev, Mihajlin, 5 Nov 2026).

### Why a top-level solution claim would be fools gold

- The only method that proves lower bounds against unrestricted Boolean circuits for explicit
  functions is gate elimination, and it is diagnosed as blocked, twice, by two independent
  groups.
- For functions in NP the best bound is 5n − o(n). To separate NP from P/poly you need
  N^{ω(1)}.
- The 2026 results got to E^NP, whose membership in NP is unknown.
- Two P = NP claims already exist and have drawn silence: Arthanari's arXiv:2606.03194
  (2 June 2026) and OpenAI's "The Unique Games Theorem" (September 2026).
- The three barriers are not refuted by any of this; they exclude *families of techniques*,
  not proofs, but no known technique survives all three and also produces an explicit
  superlinear bound for a function in NP.

### What is not fools gold

- **Auditing the 2026 artifacts.** Nobody outside the labs has checked the statements, and
  the Impagliazzo–Paturi–Williams examination has not reported. The house method from the
  Riemann book applies directly.
- **A scoped attempt at the narrowest live target**, with an explicit stopping rule. The
  best-specified candidate is the gate-elimination obstruction: derive precisely what a
  growing number of substitutions would have to supply, and either obtain a small result or
  a precise obstruction.
- **A machine-checked statement of the frontier.** PARITY's Håstad bound is already
  formalised (arXiv:2609.24188, 21 Sep 2026). What is not formalised is the frontier
  statement itself: the best known bounds, and in particular the bridge from the 2026
  results to what they do and do not imply for P vs NP. A Mathlib-only `Statement.lean`
  stating the frontier, with the *implications* that can be proved, is the same shape of
  artefact as the 2026 papers' own.

### Prior art to watch

`github.com/TomzxCode/p-np` — "A verified research corpus and Lean 4 formalization around
the P vs NP problem: route maps, claim forensics, experiments, and the p=2 core of the
Krajicek pseudo-solution program." Last updated 3 October 2026, so its statement of the
state of the art (3.1n) predates the 3.5n result. It is the closest existing thing to the
book's Part V, and a source for the 2025–2026 proof-complexity frontier.

Also noted: Krajicek's pseudo-solution programme toward AC⁰[p]-Frege lower bounds for the
pigeonhole principle (arXiv:2609.35927), and the "Thr ∘ Thr" improvement from n^{2−o(1)} to
n^{2.5−ε} (Chen–Tal–Wang, STOC 2026).

---

## Addendum 2, 28 November 2026: the priority race, and which claim is actually closest

The owner's instruction was not to audit a stale claim when the two frontier labs
are in a priority race. That is the right instinct, and checking the record
sharpened it: the race is real, documented, and it is about **ETH** and **VP ≠ VNP** —
**neither lab has claimed to have solved P vs NP.**

### The ETH race (26–27 October 2026)

| | OpenAI | Anthropic |
|---|---|---|
| Public release | 26 Oct 2026, 20:52 UTC | 27 Oct 2026, 03:07 UTC (six hours later) |
| Paper | *The Exponential Time Hypothesis is False*, 67 pp, dated 17 Oct, revised 25 Oct | *A 2^o(n) Time Algorithm for 3-SAT*, 49 pp, dated 26 Oct |
| Main theorem | for each fixed k ≥ 2, a deterministic algorithm counts the solutions of a k-CNF with n ≥ 20 variables and m clauses in time (n+m)^{O(1)}·2^{O(n log log n/√log n)} and polynomial space; in time 2^{O(n/√log n)} when m ≤ Dn | one deterministic algorithm, for every k, counts the solutions of a k-CNF in time 2^{O(min{k²n log log n/√log n, km/√log m})}, absolute constant |
| Main argument | interpolation in an auxiliary parameter | a signed expansion of two crossing equality tests into terms of low rank, the direction chosen term by term, recursed |
| Sharpest bounds by | tensor contraction, Appendix D | tensor contraction with operators on a polynomial ring, Appendices A, B, D |
| Hypotheses refuted, by its own account | ETH, SETH, Gap-ETH, NSETH, #ETH | ETH, SETH, NSETH, #ETH |
| In Lean | `exact_count_and_sat`, one machine for each k, **with the weaker exponent**; Comparator **without a second kernel** | `ETHIsFalse` and `MainTheorem` over **Mathlib's multi-stack Turing machines**; Comparator **with a second kernel, nanoda** |
| Review | working group led by Impagliazzo, Paturi and Williams | "the Lean development was reviewed by AI models; **no person is known to have checked it**" |
| What it disclaims | bounds of the form 2^{o(n)} do not transfer through polynomial-time reductions | "the result does not bear on P versus NP directly; it is purely asymptotic and yields no practical algorithm" |

**The bridge, which is the most important single fact for the book.** Ryan Williams's
Theorem 6.1 (2010): *"If the Exponential Time Hypothesis is false, then E^NP does not
have linear size circuits."* Both papers draw the corollary, and OpenAI's Corollary 1.4
makes it quantitative — a language in E^NP needing c·n√log n gates for infinitely many
n. **That is the first superlinear lower bound of any kind in the unrestricted circuit
model**, and it is a consequence of the 2026 ETH refutations. It does not settle P vs NP,
because E^NP is not known to lie in NP, but it is where the frontier actually moved.

Review status as of 28 November 2026: **the group has not reported.** Impagliazzo: "As far
as I'm concerned, this is not 100% certain"; Williams: parts looked routine, "two or three"
sections unfamiliar enough to require wider scrutiny. A fully human-readable proof is
planned, then a virtual review conference before the end of 2026 and possibly an in-person
one in 2027.

### The VP ≠ VNP race (23–24 November 2026)

- **Anthropic, 23 Nov 2026, 20:04 UTC** — `vp-vnp/` folder added to `anthropics/formal-math`.
  70-page paper *VP ≠ VNP over every field*, credited to "Claude (Anthropic)"; bound
  m^{c(log₂ m)^{1/3}} = 2^{Ω((log m)^{4/3})} gates for the Hamiltonian cycle polynomial (every
  field) and the permanent (characteristic ≠ 2), including approximating (border) circuits.
  Lean 4 formalisation, roughly 73,000 lines / 324 files. `Statement.lean` imports only Mathlib.
  Merged as 11b6c7e.
- **OpenAI, 24 Nov 2026, 01:14 UTC** — five hours and ten minutes later. 30-page paper *VP
  and VNP are different*, credited to "OpenAI"; border lower bound exp(Ω((log n)^{5/4})) over
  every field; Lean proof of the **exact** separation only, not the border bound; more than
  3,100 files and roughly 440,000 lines.
- **The priority claim.** OpenAI's `history.md`: "November 23, 2026 … VP and VNP are
  different. This result was obtained on November 6, 2026." — seventeen days before
  Anthropic's public release. The public record shows Anthropic first. The backdated
  discovery date is a claim about OpenAI's internal records that nobody outside can
  inspect, and git timestamps can be rewritten. OpenAI's README defers "to the math
  community completely on matters of credit, precedence, and concurrent work."
- **The twist.** OpenAI's VP paper cites a Claude paper on 3-SAT from early November twice,
  adapting its grid method and its square scheme. The two systems are building on each
  other's published output.
- **Neither paper lists a human author.** Anthropic's author field is the model; OpenAI's is
  the company.

### OpenAI's seven-paper family (24 November 2026)

OpenAI retitled the result *Euclidean tensor geometry and its applications to complexity and
combinatorics* and released seven papers which it says subsume the 23 November paper:
a strict hierarchy **VF ⊊ VBP ⊊ VP ⊊ VNP** over every field; exp(c(log N)²/(log log N)²) gates
for the Hamiltonian cycle polynomial and the permanent — **far beyond Anthropic's bound**;
the matrix multiplication exponent **exactly 9/4 over every field** with a matching lower
bound; finite Fourier transforms in N(log N)^{1/2+o(1)} gates with a matching lower bound;
integers multiplying in time n(log n)^{1/2+o(1)} on one fixed multitape machine, optimal under
variable-count Weak ETH; and the fixed-petal sunflower conjecture of Erdős and Rado.

### The cascade

The subject is not two claims but a field in freefall. arXiv:2611.02650 ("ETH is Dead,
Long Live SH", 5 Nov 2026) calls the wave the *mathpocalypse*: Stearns–Hunt's Satisfiability
Hypothesis survives and is equivalent to the newly proposed Weak ETH (Manurangsi, 27 Oct).
Vassilevska Williams and Zamir, *The k-Clique hypothesis is dead, for good*, arXiv:2611.09764
(November 2026). The sunflower conjecture falls to OpenAI's family.

### Which claim is closest to P vs NP

1. **The ETH refutations.** About 3-SAT itself, an NP-complete problem; *upper* bounds, the
   P = NP direction; and via Williams's Theorem 6.1 they have already produced the first
   superlinear general-circuit lower bound. Closest, and the only one with a live review
   group that has not reported.
2. **OpenAI's seven-paper family and Anthropic's VP ≠ VNP.** The closest *separation* claim,
   and the one with a live priority dispute. But over arithmetic circuits; Anthropic's paper
   says outright that its bound "does not apply to Boolean circuits".
3. **Bhattacharjee's E^NP wire bound.** Explicitly about P vs NP, lands one class short, and
   is the best available map of the gap — but a smaller claim than either lab's.

**None of the three claims P vs NP.** Any book that says otherwise will be wrong on
arrival. The honest promise is the closest thing anyone can make: the closest anyone has
come, audited, with the gap stated precisely, and with the priority dispute examined on the
evidence rather than the press release.

---

## Addendum 3, 28 November 2026: the audit surface, measured

The owner asked whether it is safer to make Bhattacharjee the subject and ignore the
labs. The deciding evidence is the size of the artifacts, which is now measured
rather than asserted.

**`github.com/anaxia-research/PvsNP`** — created 2026-11-03, last pushed 2026-11-16,
MIT licence, 0 stars, 0 forks, repository size 4,350 KB, **62 tree entries, 1,595,566
blob bytes in total**:

| Path | Contents |
|---|---|
| `papers/PvsNPPaper.pdf` | 1,442,166 bytes — the paper |
| `lean/` | `PvsNP.lean`, `PvsNP/{Blocks, Circuit, Constants, GT, Transfer, Valuation}.lean`, `audit.lean`, `audit.out`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` — **about 26 KB of Lean** |
| `paper2/lean/` | `PvsNP2.lean`, `PvsNP2/{Chain, Circuits, Constants, Treewidth, Verify}.lean`, `audit.lean`, `audit.out` — **about 16 KB of Lean** |
| `julia/` | 9 check programs plus `run_all.out` transcript |
| `paper2/julia/` | 6 check programs plus `run_all.out` transcript |
| `README.md`, `CITATION.cff`, `.zenodo.json`, `LICENSE`, `assets/banner.svg` | |

**The whole formal development is roughly 42 KB of Lean — order 1,200 lines.** It can
be read in full, built in this sandbox, and audited end to end: every theorem in
`audit.lean` checked against `audit.out`, every Julia check re-run, every claim in the
paper matched to its Lean counterpart.

**Against that, the labs' artifacts:**

| Artifact | Size |
|---|---|
| OpenAI, ETH refutation | 3,977 Lean modules, ~547,460 lines |
| OpenAI, VP ≠ VNP and the seven-paper family | > 3,100 files, ~440,000 lines |
| Anthropic, VP ≠ VNP | 324 files, ~73,000 lines |
| For scale: the Riemann artifact audited last week | 175,187 files, 17,374,215 lines |

Three orders of magnitude larger, and in constant revision: OpenAI replaced one paper
with seven on 24 November 2026. A full replay is out of reach here; a statement-level
audit is not.

**Conclusion.** The choice is not "safe" versus "current". It is *what can be audited
completely*. Bhattacharjee's can, in full, and nobody has. The labs' can only be
audited at the level of the statement file and the challenge file, while they hold
still.

### Why the labs come in anyway

Bhattacharjee's paper is a survey as well as an attempt. Section 3 is the barriers,
section 4 the known lower bounds, section 5 "the algorithmic method, the exponential
time hypothesis, its refutation and the work that followed it", section 6 the other
programmes, section 7 the repositories and a catalogue of 6,480 arXiv papers. **Auditing
his survey is auditing his account of the labs**, because each of his quantitative claims
has to be checked against OpenAI's and Anthropic's own papers and Lean files.

The labs are therefore the evidence and he is the claim. The book covers the whole of
autumn 2026 without making a moving artifact its spine.

### The question the book can ask that has not been asked

His conditional theorems rest on assumptions about the co-nondeterministic time of
MAX-3-SAT — for example, that for every ε > 0, MAX-3-SAT cannot be solved in
co-nondeterministic time O(2^{(1/2+ε)n}) — from which he derives monotone circuit lower
bounds 2^{Ω(n/log n)} and explicit families with canonical-circuit lower bounds
2^{Ω(n^{2/3−δ})}.

The 2026 results are precisely about fast algorithms for counting SAT solutions, and
both labs claim #ETH false as well as ETH false.

**So: do the 2026 results falsify the assumptions his conditional theorems need, or
leave them intact?** The new bound 2^{O(n log log n/√log n)} sits far above the
2^{O(n^{1/2+ε})} threshold his assumptions forbid, so the assumption is not
automatically falsified — but the ground has measurably moved under it and the amount
can be quantified. As far as this search went, nobody has written this down. It is a
first-class chapter and a genuine contribution, and it is checkable from primary
sources.

### What a complete audit of his artifact consists of

1. Build `lean/` and `paper2/lean/` at the pinned toolchain; confirm the axiom audit in
   `audit.lean` against `audit.out`.
2. Re-run the 15 Julia check programs and compare with the checked-in transcripts.
3. Match every numbered claim in `papers/PvsNPPaper.pdf` to its Lean counterpart, using
   the paper's own appendix if it has one.
4. Check his §4 bounds and §5 ETH account against the primary sources — the two ETH
   papers, the two VP ≠ VNP papers, and OpenAI's seven-paper family.
5. Check his §14.9 gap analysis against the class relationships it rests on.
6. Check the conditional theorems' assumptions against what the 2026 results actually
   imply.
