# Nobody Has Checked

**A Critical Audit of the Closest Attempt at P vs NP** — *Circuit Lower
Bounds, the Exponential Time Hypothesis, and the Gap That Remains*

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC
2026 First Edition · Apache License 2.0 · DOI 10.5281/zenodo.24635047

---

## What this book is

In November 2026 a mathematician posted a paper claiming the closest thing
anyone has come to P versus NP: a language in E^NP that needs more than
c·N·√log N wires in circuits whose gates may have fan-in N^{1−δ}. The paper
came with a Lean development, an axiom audit, seventy computational checks,
and a claim about where its own method stops.

The machines ran. The checks passed. The argument was never read.

This book audits the artifact. It reads the paper, reads the Lean, rebuilds
the Lean, re-runs the checks, and tables all twenty-four numbered statements
of the paper against their formalised counterparts. It reports what the
formalisation does and does not cover — and it finds that the author says the
same thing: the paper's own words are that every statement of it is proved in
the text, and that the Lean project is the machine-checked apparatus
underneath.

**The finding: formally certified, mathematically unaudited.** The formal
half is confirmed in every respect that could be checked. The mathematical
half is open: nobody has read Appendix A. The book locates the trust
boundary precisely, and it does not claim that the mathematics is right or
wrong.

The smallness is the point. The other formalisation in this story — the
claimed proof of the Riemann hypothesis — runs to 175,187 files and 17.4
million lines. This one runs to fifty-three files and 1.52 megabytes, and
that is why one person can audit it, and why this book can report exactly
where the machine checked the argument and where it did not.

## Contents

```
source/            the LaTeX manuscript
  preamble.tex     identity, design tokens, page furniture
  frontmatter.tex, body.tex, backmatter.tex
  chapters/        ch01.tex .. ch33.tex
  cover_front.tex, cover_back.tex
figures/           the cover plates and the six book figures
research/          the audit: findings, source ledger, discovery log,
                   corrections, book plan, cover draw
artifact/          the audited artifact, unaltered, with provenance
build/             the build scripts, the figure generators, the index marker
output/            the finished PDF
```

## Building it

```sh
./build.sh          # the book: four XeLaTeX passes, makeindex, word count
sh build/make_covers.sh   # the two cover plates
python3 build/make_figures.py   # the six figures
```

The build needs the fonts in `fonts/` installed, or the house faces
available by name. The book is typeset with XeLaTeX and LuaLaTeX-compatible
fontspec.

## The audit, in one page

| | |
|---|---|
| The artifact | 53 files, 1,595,566 bytes; a forty-page paper, 890 lines of Lean across eleven modules, 20 Julia programs |
| The version audited | the Zenodo v2.0.0 PDF of 12 November 2026, pinned by SHA-256 `4e4da48d…` |
| What was checked | provenance; the hygiene scan; the build; the axiom audit (46 + 28 results); the finite checks (44 + 26, reproduced line for line); the twenty-four-statement correspondence |
| What was found | every check passed; no error in the mathematics; no headline theorem formalised |
| The finding | formally certified, mathematically unaudited |
| The cost | 974 s for the first module on local disk, 2,112 s from the network mount; more than 3 GB of memory; one Lean process at a time |

## Sources

Every source relied on is listed in full in the book's Notes and References,
and every one is marked verified or otherwise in `research/source_ledger.md`.
The audit's own errors are recorded, with the wrong reasoning left visible, in
`research/corrections.md`.

## Licence

Apache License 2.0. The source of the book — manuscript, figures, cover
artwork and build scripts — is in this repository and is published under the
same licence.
