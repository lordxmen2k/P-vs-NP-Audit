# Provenance of the audited artifact

Everything in this directory is **not ours**. It is the work of Deep Bhattacharjee,
obtained from his public distribution points, and it is vendored here so that any
reader can check our audit rather than take it on trust. Nothing in it has been
modified. The one thing we add is `audit_reproduced.out`, our own re-run of his
axiom audit.

## What was obtained, and from where

| Item | Source | Identification |
|---|---|---|
| The paper | `papers/PvsNPPaper.pdf` inside the repository | SHA-256 `4e4da48d71d0f7f5d68f65f49a8b7bab038983447c15af6294218865f054f183` |
| The repository | `https://github.com/anaxia-research/PvsNP` | commit `765e21f1eae3a96a14f77d3b314dd9ce0a8d9342`, 16 November 2026 |
| The repository's former name | `https://github.com/creelie/pvsnp` | 301-redirects to the same repository, id 1444953046; the Zenodo record still carries the old URL |

The repository was cloned with `git clone --depth 1` and its `.git` directory was then
removed, so the vendored tree carries no upstream history. The commit hash above is
the record of what was taken.

## The paper is one of several versions, and they are not the same document

This matters more than it looks, and the book will state it precisely.

| Version | Where | Date | Note |
|---|---|---|---|
| Preprints v1 | `10.20944/preprints202611.0576.v1` | 4 November 2026 | titled *Superlinear Wire Lower Bounds toward P versus NP*; the PDF here names this as the version it revises |
| Zenodo v1.0.0 | `10.5281/zenodo.23934035` | 4 November 2026 | "LaTeX source and verification code" |
| **Zenodo v2.0.0** | **`10.5281/zenodo.24163297`** | **12 November 2026** | **the version in this repository**, titled *Superlinear Wire Lower Bounds for Gates of Fan-In N^(1-delta)*; this is the DOI the repository's own badge points at |
| Preprints v3 | `10.20944/preprints202611.0576.v3` | 18 November 2026 | same title as v2 |
| `paper2/` | in the repository | — | checks for a **second** paper, *Superlinear Lower Bounds for Unambiguous Circuits and Integer Tensor Networks*, which cites Preprints v2 |

The PDF vendored here carries the date **12 November 2026** in its footer and the note
"This paper is a substantially elaborated and revised version of the preprint
doi:10.20944/preprints202611.0576.v1". So the repository's badge, the PDF's own
footnote, and the preprint record name three different identifiers for what a reader
will assume is one paper. The audit is pinned to the **PDF with the SHA-256 above**,
and to nothing else.

## What is in the repository

```
papers/PvsNPPaper.pdf        1,442,166 bytes   the paper, 40 pages, A4
lean/                                     Lean 4 project over Mathlib v4.35.0
  PvsNP.lean                               the root module
  PvsNP/Circuit.lean         204 lines      Lemma 9.2, the correctness of the contraction
  PvsNP/Blocks.lean           72 lines      block ranges, partial sums, edge counts
  PvsNP/GT.lean               47 lines      the matrix [x >= y]: determinant one, full rank
  PvsNP/Valuation.lean       125 lines      two-adic valuations, integrality, W(0) = I
  PvsNP/Transfer.lean         33 lines      the arithmetic of the transfer theorem
  PvsNP/Constants.lean       116 lines      every numeric constant of Appendix B
  audit.lean / audit.out      49 lines      46 `#print axioms` and their transcript
  lakefile.toml, lake-manifest.json, lean-toolchain
paper2/                                  checks for the second paper
  lean/                                  28 theorems, own audit
  julia/                                 6 check programs
julia/                                   9 check programs plus run_all.out
README.md, CITATION.cff, .zenodo.json, LICENSE (MIT), assets/banner.svg
```

**969 lines of Lean in total**, 597 for the main development and 372 for `paper2`,
excluding the two audit files. Fifteen Julia check programs.

## Licence and attribution

The upstream work is MIT licensed and belongs to Deep Bhattacharjee
(ORCID 0000-0003-0466-750X). It is vendored here unaltered, for the purposes of
criticism and review, with attribution, and the source is linked. Nothing in this
directory is redistributed under any other terms. The book's licence, Apache-2.0,
covers our own writing and our own artifacts, not this one.

## How to reproduce our checks

```sh
cd artifact/PvsNP/lean
elan toolchain install leanprover/lean4:v4.35.0     # as pinned by lean-toolchain
lake exe cache get
lake build
lake env lean audit.lean
```

and for the finite checks, with Julia installed:

```sh
cd artifact/PvsNP && julia julia/run_all.jl
```

`../../build_lean.sh` does the first sequence and diffs the result against the
checked-in `audit.out`.
