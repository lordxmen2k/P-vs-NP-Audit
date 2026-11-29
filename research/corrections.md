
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
