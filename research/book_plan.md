# Book plan — proposed architecture

Derived from the M1 research as collected on 28 November 2026, and from the
audit findings in `audit_findings.md`. This is a proposal for approval; no prose
has been written and no structure is committed.

**Working title:** *Nobody Has Checked: A Critical Audit of the Closest Attempt
at P vs NP* — *Circuit Lower Bounds, the Exponential Time Hypothesis, and the
Gap That Remains*

Alternative: *How Close Is Close? A Critical Audit of the Best Attempt at P ≠ NP*

**The audit is pinned to a version.** The text audited is the Zenodo v2.0.0
PDF of 12 November 2026, SHA-256 `4e4da48d…`. The preprint of 20 November 2026
is a different, broader paper with a different title, and it contains results
that are not in the audited artifact at all. The book states this on its first
page and in its colophon. A book that audited "the paper" without naming
which one would be wrong in a way the reader could not detect.

**Shape:** seven parts, thirty-three chapters, roughly 300 pages, in the house
format of the Riemann book (6 × 9 in, Outfit and DejaVu Sans Mono, Apache-2.0,
DOI 10.5281/zenodo.24635047). Every chapter opens with a hook, carries a Key
Takeaways box, and closes the argument it opened.

---

## Why this order

The research says the book has one spine and two flanks, and the order follows
that rather than the usual "history, then the claim, then the verdict".

- The **spine** is the audited artifact and the trust boundary around it. That
  is where the findings are, and it is the thing no book can currently do.
- The **first flank** is the question itself, which the reader needs before
  the audit means anything.
- The **second flank** is the surrounding field — the 2026 results, the priority
  race — which the audited paper surveys and misstates in two places, and which
  the audit therefore has to correct rather than repeat.

Putting the audit in Part V rather than last is a deliberate departure from
the Riemann book's order. There, the artifact came last because the claim was
enormous and its chain long. Here the artifact is 969 lines and the claim's
formal content is small, so the audit can come early and the surrounding field
be read *through* it.

---

## Part I — The Claim (Ch 1–2)

1. **What was claimed.** The remark of 20 November 2026; the claim and its
   attribution, including the part that is easy to leave out — that the author
   says he found it working with Claude, and that the remark is his own
   self-described "slop" summary.
2. **The artifact, and the version problem.** Fifty-three files and 1.52 MB:
   a forty-page paper, 890 lines of Lean across fifteen files, and twenty Julia
   programs. Seventy computational checks and 74 audited results. **And the
   version problem**, now a chapter of its own: five publication events, four
   DOIs, one concept DOI, two titles, and a merge on 20 November that folded
   the second paper into the first. The book audits the **12 November** text,
   pinned by SHA-256, and says so on the first page.

   The artifact's smallness is the point, and the book must not blur it with
   the much larger artifact in the same story. *The Riemann hypothesis
   development that was claimed in November 2026 runs to 175,187 files and
   17.4 million lines. This one runs to fifty-three files and 1.52 MB.* That
   is why an audit of it is possible at all, and it is the reason the book
   exists in the shape it does.

## Part II — The Question (Ch 3–6)

3. **P, NP, and what "easy to check" means.** From first principles: a decision
   problem, a machine model, polynomial time, certificates. Cook, Levin, Karp,
   and the prehistory in Gödel's 1956 letter.
4. **The equivalent criteria**, and why the choice among them is not
   arbitrary: Cook–Levin, NP-completeness and the census, the circuit form
   (`NP ⊄ P/poly`), and the counting form.
5. **The positivity forms.** Weil's criterion as `Σ ĝ(ρ)ĝ(1−ρ) ≥ 0`, Landau's
   oscillation theorem and the one-sided bound that suffices, Guinand's
   refinements. The correction that `Σ g(γ) ≤ g(0)` is *not* the statement.
6. **The walls.** Relativization, natural proofs, algebrization — and the
   fourth, locality, which the audited paper introduces and the standard
   literature does not always list. What each barrier rules out, and what none
   of them rules out.

## Part III — The Frontier (Ch 7–10)

7. **The linear barrier.** Shannon's counting, and the whole subsequent
   history of explicit lower bounds: Schnorr, Blum, Find–Golovnev–Hirsch–
   Kulikov, Li–Yang's 3.1n, and Mishra–Santhanam's 3.5n. *The audited paper
   cites the second of these and not the third (finding C1).*
8. **Bounded depth.** AC⁰, the Håstad exponent, and the 2026 improvement the
   audited paper omits entirely (finding C2a) — with the note that
   near-maximal depth-three bounds would imply unrestricted bounds beyond 3.5n.
9. **The algebraic world.** VP, VNP, the permanent, Valiant's conjecture, and
   the two November separations with their priority dispute. What an arithmetic
   separation does and does not say about a Boolean one.
10. **The algorithmic side.** ETH, SETH, #ETH, NSETH, the sparsification
    lemma, and what the October refutations changed. And what they did not.

## Part IV — The Method, Step by Step (Ch 11–15)

11. **The counting algorithm.** Theorem A: what it computes, on what circuits,
    in what time.
12. **The tensor network and its parametrisation.** OpenAI's contraction
    theorem, the degree `s^(9/10)`, and the extension to `s^(1−δ)` — including
    Appendix A, which reproduces the proof so that every step is on the page.
13. **The transfer.** Theorem D in general form, and the arithmetic of it, as
    Williams's method: guess a small circuit, reduce locally, check by counting.
14. **The ceiling, computed.** The two-thirds bound as a literal constant in
    the segment-degree threshold arithmetic, and the three interlocking
    constraints that stop the method at √log N and at fan-in N^(1−δ).
15. **The reach of the method.** Zero-one programs, the seesaw, the averaging;
    what Theorem B does and does not give.

## Part V — The Audit (Ch 16–22)

16. **What was audited, and how.** The artifact by SHA-256, the repository by
    commit, the versions by DOI; the four kinds of check and what each can
    settle.
17. **The development, module by module.** Six modules, 597 lines, what each
    proves.
18. **The axiom audit.** 46 names, the transcript, the three standard axioms —
    and, for `paper2`, 28 more.
19. **The trust boundary.** What is formalised, what is partial, what is prose:
    the combinatorial core and the arithmetic against the analysis and the
    reduction. The central finding, stated without softening and without
    exaggeration.
20. **The finite checks.** 44 and 26, both reproduced line for line.
21. **The claim table.** All twenty-four numbered statements, with their Lean
    counterparts, including the four Appendix A identities that are `Bool`
    computations verified only for small `a`, and no induction step.
22. **Two currency lapses**, and what they say about a survey written in the
    same month as the results it missed.

23. **The merge.** How a paper of five hundred pages, with a seventy-line
    Lean project and a second paper's worth of material in the repository,
    became a different paper with a different title and a broader abstract in
    eight days. What is in the audited artifact, what is in v3 and not in the
    artifact, and why a reader has to be told which one they are reading.

## Part VI — The Surrounding Field (Ch 24–28)

24. **Two labs, five hours apart.** The priority race on the evidence:
    commit timestamps, the backdated discovery date, the cross-citation, and
    the absence of a human author from either paper. Reported, not adjudicated.
25. **The ETH refutations and the review that has not reported.** The
    Impagliazzo–Paturi–Williams examination, what has been said, and what has
    not.
26. **The NSETH claim.** The stated deterministic bound against the stated
    co-nondeterministic consequence, and the family of 2026 conditional lower
    bounds that hangs on it. **The book's own contribution.**
27. **The paper nobody has read.** `paper2/` — 372 lines, 28 audited results,
    26 checks reproduced, a complete combinatorial lemma and a complete
    algebraic characterisation. The better formalisation is the unread one.
28. **What a machine check establishes**, and what it cannot: the statement
    question, the kernel question, the truth question, in that order.

## Part VII — The Finding (Ch 29–33)

29. **The trust boundary, stated.** The audit's finding in one page.
30. **Three possibilities**, and what evidence would decide between them:
    the artifact contains the missing ingredient; the remark is out of date;
    the formal theorem is weaker than the headline.
31. **A protocol for a reader who wants to settle it.** Where the audited
    paper's own path diverges from the 2026 results, and which of the twenty-four
    statements to read first.
32. **The cost of verification, measured.** 974 seconds for the first module;
    3.4 GB for the parallel build; the network filesystem; the heap ceiling.
    What a reader needs before starting.
33. **The verdict.** Formally certified, mathematically unaudited — and what
    would change it.

---

## Figures and tables

| | |
|---|---|
| Fig. 1 | The eight-link proof chain, from Mathlib's `RiemannHypothesis` down to the proved fixed-point formula |
| Fig. 2 | The library census by directory, on a logarithmic scale |
| Fig. 3 | Explicit circuit lower bounds by model — the audited paper's Figure 1, redrawn and **corrected** with the 2026 results |
| Fig. 4 | The autumn-2026 timeline, 5 October to 27 November |
| Fig. 5 | Growth rates compared: 2^n, 2^{O(n log log n/√log n)}, and n^c — the reason a subexponential algorithm is not a polynomial one |
| Fig. 6 | Formalisation coverage: the twenty-four numbered statements, by category |
| Fig. 7 | The dimensional gap: the saving measured in circuit size `s` against the number of variables `n` |
| Fig. 8 | The cost of verification: build time and resident memory per module |
| Tab. 1 | Library census |
| Tab. 2 | The claim table, all twenty-four statements |
| Tab. 3 | The axiom audit, both developments |
| Tab. 4 | What was checked, and what each check can settle |
| Tab. 5 | The hardware, and what it cost |

## Back matter

Glossary (~50 terms), index (~90 headwords), Notes and References with every
source marked verified, Further Reading with the competing books and what each
misses, an appendix carrying the twenty-four-statement table in full, and the
colophon.

---

## Two decisions this plan needs

1. **Is Part VI wanted?** It is the only part that is about something other than
   the audited artifact, and it is where the live news is. It can be cut to
   two chapters and the book becomes tighter and more focused on the audit, at
   the cost of leaving the owner in the dark about the field they are writing
   about.
2. **How much of the audit is a negative result?** The finding is that the
   formalisation covers the skeleton and the arithmetic and not the analysis
   and the reduction. That is a statement about *scope*, not about
   correctness, and the book must not let a reader mistake one for the other.
   The plan handles this by making the trust boundary its own chapter (19) and
   by giving the author's own labelling of his scope (Appendix C, footnote 6,
   Section 1.2) its own place in the text.

## The live risk, stated

The Impagliazzo–Paturi–Williams examination has not reported, OpenAI's
seven-paper family has barely been read by anyone, and P vs NP itself could be
claimed at any time. The architecture above is built so that a reversal does
not require a rewrite: every status claim is dated, the three possibilities in
Chapter 29 are stated as alternatives rather than as conclusions, and Part VI
reports positions with their evidence rather than with a verdict. If the ETH
refutation is refuted, the book loses one chapter's worth of news and keeps
its audit intact.
