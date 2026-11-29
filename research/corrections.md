
---

## F. Two errors of this audit's own, caught before they reached the book

The corrections log for a book that audits a claimed proof should record the
auditor's own errors with the same prominence as the subject's. Two were caught
in this project, both before a chapter was written.

### F1. The audited artifact's size was wrong, and wrong in a way that flattered the story

The first draft of the book plan and of the Zenodo record described the audited
artifact as "a Lean development of 175,187 files" with "17,374,215 lines" and
"818,755 declarations". **Those figures belong to a different artifact.** They
are the figures for the claimed proof of the Riemann hypothesis that was
announced on 20 November 2026 --- 175,187 files, 17,374,215 lines, 1,030,531,854
bytes --- which was audited in a separate project.

The audited artifact is **fifty-three files and 1,595,566 bytes**: a
forty-page paper, fifteen Lean files totalling 890 lines of module source, and
twenty Julia programs. The figures were carried over from the previous project
and not checked, which is exactly the failure mode this log exists to catch.

The correction does not weaken the book; it is the book's central contrast. The
Riemann development runs to 175,187 files and 17.4 million lines. This one runs
to fifty-three files and 1.52 MB. **That is why an audit of it is possible at
all**, and the contrast between the two artifacts is now stated explicitly in
the book plan and in the Zenodo description rather than left implicit.

### F2. An arithmetic error about an exponent

The audit initially doubted the claim that the 2026 refutation of the
Exponential Time Hypothesis entails the refutation of NSETH, on the ground that
the stated deterministic bound `2^{O(n log log n / sqrt(log n))}` is "far larger
than 2^{(1-eps)n}". It is not: the exponent `n log log n / sqrt(log n)` is
`o(n)`, so the bound **is** `2^{o(n)}`, which is contained in `2^{(1-eps)n}`
for every `eps > 0`; and a deterministic algorithm is a special case of a
nondeterministic one. The doubt was withdrawn after the paper was read
directly. The reasoning error, and not the claim, was the wrong part.

**What these two have in common.** Both were claims about numbers that were
carried in the head rather than checked against the source, and both were
caught by going back to the artifact. The standing note for this project is
the same as the one in the corrections log of the previous book: *read the
primary source before doubting it, and when the primary source agrees with the
claim, check your own arithmetic.*

### F3. An imprecise account of why the VP ≠ VNP claims are not P vs NP

The discovery log originally said that the arithmetic separation "is not P vs
NP" because "every VP circuit converts to a Boolean AND-OR-NOT circuit of
depth O((log n)²)", so that the corresponding Boolean statement would be
weaker than NP having no polynomial-size circuits. That is a statement about
the *quantitative* bound failing to transfer. It was used, wrongly, as if it
settled the *class-level* question.

The class-level question was checked against the primary sources on 29
November 2026 — Anthropic's `VP ≠ VNP over every field`, §1.1 and §1.3, and
Bürgisser's "Cook's versus Valiant's hypothesis" (TCS 235(1):71–88, 2000,
DOI 10.1016/S0304-3975(99)00183-8). The accurate position is:

- It is **not known** whether VP ≠ VNP implies P ≠ NP. Anthropic says so
  directly: "it is not known whether Valiant's conjecture implies Boolean
  separations such as P ≠ NP, while in the other direction a separation of
  Boolean circuit classes is known to imply Valiant's conjecture over
  appropriate fields."
- The implication that *is* known points the other way: if Valiant's
  hypothesis is **false** (VP = VNP) over a field of characteristic zero then,
  under GRH, the polynomial hierarchy collapses to the second level
  (Bürgisser, Corollary 1.2). The contrapositive is that the expected
  non-collapse of PH already implies an algebraic separation.

The error was the same species as F1 and F2: a claim carried in the head
rather than read off the source, and one that flattered the story by making
the labs' results look closer to P vs NP than the labs themselves say they
are. Nothing written into the book needed changing, because the chapter was
written after the sources were read; the discovery log and the source ledger
were corrected instead, and the book states the sourced position, including
the two missing translations (arithmetic → Boolean, and nonuniform →
uniform).

### F4. The count of formalised statements in the claim table

The audit findings originally said that "six" of the twenty-four numbered
statements have a formalised counterpart. Counting the rows of the table as
it stands gives **eight** rows with a Lean counterpart — Corollary 8.5,
Theorem 9.1, Lemma 9.2, Lemma 9.3, Lemma 11.4, Theorem 11.5, Theorem 12.4
and Lemma A.2 — of which seven are partial and one (Lemma 9.3, the size
bookkeeping) is fully formalised. The book uses the count the table
supports. The substance of the finding is unchanged: no headline theorem is
formalised.

### F5. The size of the Lean development

The findings originally gave the two developments as "969 lines (597 in
`lean/`, 372 in `paper2/lean/`, excluding the audit files)". Measured
against the repository as checked out at commit 765e21f, the correct
figures are **890 lines of module source across eleven module files** (597
in `lean/PvsNP/`, 293 in `paper2/lean/PvsNP2/`), or **980 lines across
fifteen `.lean` files** if the two root import files and the two
`audit.lean` files are included. The "372" figure for the second
development could not be reproduced under any counting convention tried.
The book uses the measured figures and states the convention.
