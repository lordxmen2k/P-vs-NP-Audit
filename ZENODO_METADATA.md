Title: Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP

Subtitle: Circuit Lower Bounds, the Exponential Time Hypothesis, and the Gap That Remains

Creator: Gerald Enrique Nelson Mc Kenzie
Publisher: Tico Internet LLC
Edition: 2026 First Edition
License: Apache License 2.0
DOI: 10.5281/zenodo.24635047
Publication type: Book
Language: eng

Description
-----------

In November 2026 a mathematician published a paper with a Lean development of
fifty-three files and 1.52 megabytes attached to it, claiming the closest thing
yet to a proof of P versus NP: a language in E^NP that needs more than
c N sqrt(log N) wires in circuits whose gates have fan-in N^(1-delta). The paper
came with 890 lines of Lean 4, an axiom audit, seventy computational checks,
and a claim about where the method stops. The Lean and the checks have never
been independently audited. Neither has the paper's own survey of the field it
sits in.

The smallness is the point. The other formalisation in this story -- the
claimed proof of the Riemann hypothesis -- runs to 175,187 files and 17.4
million lines. This one runs to fifty-three files, and that is why one person
can audit it in a week, and why the book can report exactly where the machine
checked the argument and where it did not.

This book audits the artifact. It reads the paper, reads the Lean, rebuilds the
Lean, re-runs the checks, and tables all twenty-four numbered statements of the
paper against their formalised counterparts. It reports what the formalisation
does and does not cover, and it finds that the author says the same thing: the
paper's own words are that every statement of it is proved in the text, and
that the Lean project is the machine-checked apparatus underneath. The
book's finding is that the claim is formally certified and mathematically
unaudited, and it locates the trust boundary precisely rather than asserting
that the mathematics is right or wrong.

The book also reports the field the paper stands in. Between 5 October and
27 November 2026 the Exponential Time Hypothesis was refuted twice, by two
competing laboratories, with machine-checked proofs; the algebraic analogue
VP versus VNP was separated twice, five hours apart, with a priority dispute
still open; the depth-three lower bound that had stood since Håstad was broken
three times; and the best known lower bound for explicit functions moved from
3.1n to 3.5n. The paper under audit, written on 12 November, reports the first
of those results and misses the other two.

The mathematics is explained from first principles: the definition of P and NP
and the meaning of a check, the equivalent criteria, the positivity forms of
Weil's criterion and Landau's oscillation theorem, relativization, natural
proofs, algebrization and the locality barrier, the counting algorithm, the
tensor-network contraction it rests on, and the three interlocking constraints
that stop the method at sqrt(log N) and at fan-in N^(1-delta). A reader with a
mathematics background can follow the argument and see exactly where it stops.

Attribution: the mathematics examined in this book is the work of Deep
Bhattacharjee, who published the paper, the Lean development and the checks in
public under his own name. This book reads that mathematics, audits it, and
reports what it establishes and what it does not.

This book is for readers who want the mathematics and are willing to be walked
through it, for readers who work on formal verification and want to know what
the trust boundary actually is, and for readers who want to know how to
evaluate the next claim of this kind.

285 numbered pages, plus full-bleed front and back covers. 34 chapters in 7
parts, 9 original figures, 6 tables, 44 glossary terms, 86 index headwords, 243
PDF bookmarks.

The Lean development examined in the book is the work of Deep Bhattacharjee and
is not redistributed here. This book quotes from the paper and from the
submitted source for the purposes of criticism and review, with attribution, and
links to the original.

The source code for the book itself is published at
https://github.com/lordxmen2k/P-vs-NP-Audit

This book is published under the Apache License, Version 2.0. The complete
licence text is available at https://www.apache.org/licenses/LICENSE-2.0.

Subject headings: Computational complexity -- Mathematical verification; Number
theory -- Computational methods; Formalization (Computer science); Proof
assistants; Boolean functions -- Complexity; Theta functions; Iwasawa theory.

Keywords
--------

Generic (10): mathematics; number theory; proof; theorem prover; formal
verification; computer-assisted proof; open problems; mathematics book; research
monograph; mathematical criticism.

Specific (10): Riemann hypothesis; P versus NP; Lean 4 theorem prover; Deep
Bhattacharjee; two thirds of zeros on the critical line; Weil criterion;
theta lift; Stepanov method; Vandiver conjecture; holomorphic Lefschetz
fixed-point formula.

Notes
-----

Figures current as of 21 November 2026, 13:55 UTC. The audit is pinned to the
Zenodo v2.0.0 PDF of 12 November 2026, SHA-256
4e4da48d71d0f7f5d68f65f49a8b7bab038983447c15af6294218865f054f183. The
preprint of 20 November 2026 is a different and broader paper with a different
title, and it contains results that are not in the audited artifact at all;
the book reports that development separately and does not audit it.
