# Build Notes

**Title:** Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP
**Subtitle:** Circuit Lower Bounds, the Exponential Time Hypothesis, and the Gap That Remains
**Author:** Gerald Enrique Nelson Mc Kenzie
**Publisher / imprint:** Tico Internet LLC
**Edition:** 2026 First Edition
**Licence:** Apache License 2.0
**DOI:** 10.5281/zenodo.24635047 (single field, `source/preamble.tex`, `\bookDOI`)
**Facts current as of:** 21 November 2026, 13:55 UTC

---

## Extent

| | |
|---|---|
| Trim size | 6 × 9 in (432 × 648 pt) |
| Pages | 229 (227 numbered + full-bleed front and back covers) |
| File size | 1.1 MB |
| Word count | 52,398 (body, front matter and back matter, excluding the cover artwork and the LaTeX control words) |
| Chapters | 33, in 7 parts |
| Figures | 6 (all computed; no artwork is borrowed) |
| Tables | 17 |
| Key Takeaways boxes | 33 — one per chapter |
| Seamnote boxes | 23, plus 4 “Deeper” boxes and 3 “Common Myths” boxes |
| Index entries | 86 headwords, 404 marks in the text |
| Glossary terms | 60 |
| Fonts embedded | Outfit, DejaVu Sans Mono, Fira Math — all subsets, all embedded |
| PDF bookmarks | 216 outline entries matching the table of contents |
| Link annotations | 679 in total: the external URIs (the Apache licence, the DOI on the copyright page, the DOI in the colophon, the source repository) plus internal cross-references from the table of contents, figures, lists and index |

### Structure

| Part | Chapters | Content |
|---|---|---|
| I | 1–2 | The claim, the artifact, and the version problem |
| II | 3–6 | P, NP and the equivalent forms from first principles; the positivity forms; the four walls |
| III | 7–10 | The frontier: the linear barrier, bounded depth, the algebraic world, the algorithmic side |
| IV | 11–15 | **The method, step by step** — the counting algorithm, the parametrised contraction, the transfer, the ceiling computed, the reach of the method |
| V | 16–23 | **The audit** — what was checked, the modules, the axiom audit, the trust boundary, the finite checks, the twenty-four-statement table, the two currency lapses, the merge |
| VI | 24–28 | The surrounding field: the priority race, the review that has not reported, the NSETH claim, the paper nobody has read, what a machine check establishes |
| VII | 29–33 | The finding: the trust boundary stated, the three possibilities, a protocol for a reader, the cost of verification measured, the verdict |

**Attribution.** The mathematics — the paper, the Lean project, the Julia
checks, the method and the author’s own account of where it stops — is the
work of Deep Bhattacharjee, and is attributed as such on the title page, the
copyright page, the cover, the back cover and in Chapter 16. This book is the
analysis and the exposition of it.

## Cover

**Style drawn:** minimalist geometric.

The style was drawn at random from the fixed pool, as required. The procedure
and its seed are recorded in `research/cover_draw.json`:

```
seed_material : "Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP | Tico Internet LLC | 2026-11-21"
seed          : 21530166743142958
method        : python random.Random(seed).choice on a shrinking list, 14 draws
draw order    : minimalist geometric, cyberpunk neon, vintage NASA poster,
                watercolour, art deco, Swiss / International style, isometric 3D,
                woodcut / linocut, holographic gradient, retro sci-fi pulp,
                paper-cut layers, blueprint / technical drawing, vaporwave,
                ink and line art
DRAWN         : minimalist geometric
```

**Sanity check against the subject.** The cover is the book’s argument drawn
as a picture: on a plain ground, a hairline grid, two straight lines for the
linear and the quasi-linear lower bounds, a dashed curve for the exponential
ceiling, and a lattice of circles for the circuits. That is minimalist
geometric in execution, and the subject — a gap between two growth rates —
suits it: the picture is a measurement, not an illustration. The plates are
generated in house by `build/make_cover_art.py`; no watermarks, no service
names, no logos, no badges, and no AI-service identifiers on any image.

The front plate carries the full identity block — title, subtitle,
attribution, author, imprint, edition, licence and DOI — and the back plate
carries the blurb, the seven parts and the same identity. Both are full
bleed, with no 3-D book spine, no binding and no page edges.

## The figures

Six, all computed by `build/make_figures.py` from the numbers the text uses,
in the house palette, and all vector PDF at the text width:

| | | |
|---|---|---|
| Fig. 7.1 | the record of explicit lower bounds, and the depth-three bound that fell | Ch. 7 |
| Fig. 10.1 | growth rates: why a subexponential algorithm is not a polynomial one | Ch. 10 |
| Fig. 13.1 | the dimensional gap | Ch. 13 |
| Fig. 21.1 | what the machine checked: the twenty-four statements by category | Ch. 21 |
| Fig. 22.1 | the autumn of 2026 | Ch. 22 |
| Fig. 32.1 | the cost of the build | Ch. 32 |

## Claims flagged as uncertain, or not established

1. **The mathematics of the audited paper.** Not audited. This is the
   book’s central finding and not a gap in it: the finding is that nobody has
   read Appendix A.
2. **The preprints v3 full text.** Could not be retrieved — preprints.org
   and the Zenodo record API refused the address this book was written from.
   The comparison in Chapter 23 is of titles and abstracts, and the book says
   so where it makes the comparison.
3. **The mathematics of the two November 2026 claims.** Not audited. The book
   reads them for what they claim about the field and checks those claims
   against the audited paper’s survey.
4. **The input-obliviousness of the 2026 counting algorithm.** Not stated in
   the October paper, and not checked here. Chapter 26 identifies it as the
   one qualifier that decides whether a family of 2026 conditional lower
   bounds falls.
5. **The review of the ETH refutation.** Not reported as of 21 November 2026.
   Every statement about it is dated and attributed.

## Corrections made during the build

Four, all recorded in `research/corrections.md` with the wrong reasoning left
visible: the size of the audited artifact (it had been carried over from the
previous audit), an arithmetic error about the exponent in the NSETH
refutation, the count of formalised statements in the claim table, and the
figure for the length of the Lean development. Two further errors in this
book's own sources — the framing of why the VP ≠ VNP claims are not P vs NP,
and two contaminated build-time measurements — are recorded in the discovery
log and in the corrections file.

## Items needing the owner's review

1. **The three questions put at the start of the project and never answered:**
   whether the architecture in `research/book_plan.md` is approved; whether
   the title is final; and whether the book should carry the source
   repository URL on the copyright page (it does, and the Riemann book did).
2. **The DOI.** `10.5281/zenodo.24635047` is a single field in
   `source/preamble.tex` (`\bookDOI`) and is changed in one edit.
3. **The facts date.** `21 November 2026, 13:55 UTC`, in
   `source/preamble.tex` (`\bookFactsDate`) and on the copyright page. The
   audit's own last measurement was made on 29 November 2026, which is
   recorded in the audit files rather than in the book's date line, because
   the book's claims are dated to the state of the field on 21 November.
4. **The v3 preprint.** If the owner can reach the full text, Chapter 23
   would need a paragraph and the version chain a row.

## Build

```sh
./build.sh                      # the book
sh build/make_covers.sh         # the cover plates
python3 build/make_figures.py   # the figures
python3 build/mark_index.py     # the index marks (idempotent)
```

The build is four XeLaTeX passes and a `makeindex` run, with the word and
page counts injected into the colophon. Verification: `grep -c '^!' main.log`
for errors, `grep -c 'Missing character' main.log` for glyphs, `grep -c
'Overfull' main.log` for boxes, and a `pdftotext -bbox` sweep for text outside
the text block and for overlapping words. The last build: **0 errors, 0
missing characters, 1 overfull box of 2.75 pt in a table cell, 0 warnings.**
