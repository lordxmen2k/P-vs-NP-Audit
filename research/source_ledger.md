# Source ledger

Every claim in the book will rest on a source in this ledger. Where a citation is
carried over from the paper under audit, the paper's own bibliography entry is noted,
but the underlying work is the source and is listed here.

Status: 28 November 2026. Items marked **[verified]** were retrieved and read during
the research phase; items marked **[to verify]** are known from the paper's
bibliography and still need a publisher record checked before they are cited in our
own text.

---

## 1. The artifact under audit

| # | Source | Identified by | Retrieved | Supports |
|---|---|---|---|---|
| 1.1 | Bhattacharjee, D., *Superlinear Wire Lower Bounds for Gates of Fan-In N^(1-delta)*, 40 pp, A4 | Zenodo `10.5281/zenodo.24163297` v2.0.0, publication date 12 November 2026 | **[verified]** PDF, SHA-256 `4e4da48d71d0f7f5d68f65f49a8b7bab038983447c15af6294218865f054f183`, vendored at `artifact/PvsNPPaper.pdf` | The whole of Parts I and II: Theorems A–D, Proposition 11.9, Theorem 12.4, the three barriers, the census of lower bounds, the account of the ETH refutation, and Section 12's limits |
| 1.2 | Bhattacharjee, D., *Superlinear Wire Lower Bounds toward P versus NP*, v1 | `10.20944/preprints202611.0576.v1`, 4 November 2026 | **[verified]** as cited in 1.1's footnote and in `research/discovery_log.md` | The version the vendored PDF revises; the version whose §14.9 gap table and 6,480-paper catalogue first appeared |
| 1.3 | Preprints v1 | `10.20944/preprints202611.0576.v1`, posted 4 November 2026, DOI registered 2026-11-06T02:54:28Z; title *Superlinear Wire Lower Bounds Toward P Versus NP* | **[verified]** via the Crossref record | The first version, with the `s^{4/5}` and `s^{2/3}` bounds |
| 1.3b | Preprints v2 | `10.20944/preprints202611.0576.v2`, DOI registered 2026-11-16T07:33:37Z; title *Superlinear Wire Lower Bounds for Gates of Fan-In N^(1-delta)* | **[verified]** via the Crossref record | The same title and abstract as the audited Zenodo v2.0.0 |
| 1.3c | Preprints v3 | `10.20944/preprints202611.0576.v3`, DOI registered 2026-11-20T01:11:50Z; title *Wire Lower Bounds for Gates of Fan-In N^(1-delta)* | **[verified]** via the Crossref record; **full text not retrievable** — preprints.org refused this address | **The merged paper**: the E^NP bound, plus unambiguous circuits, plus integer tensor networks, plus a language in S2E needing 2^(N-N^(1-delta))/16 |
| 1.4 | Zenodo v1.0.0 of the same work | `10.5281/zenodo.23934035`, 4 November 2026 | **[verified]** as a record | "LaTeX source and verification code" of v1 |
| 1.5 | Zenodo all-versions record | `10.5281/zenodo.23934034` | **[verified]** as a record | Version chain |
| 1.6 | The author's repository | `github.com/anaxia-research/PvsNP`, MIT, commit `765e21f1eae3a96a14f77d3b314dd9ce0a8d9342` (16 November 2026), formerly `github.com/creelie/pvsnp` (301 → repository id 1444953046) | **[verified]** cloned, tree vendored at `artifact/PvsNP/` | The 969 lines of Lean, the 46-line axiom audit, the 15 Julia check programs, the `paper2/` checks for the second paper |
| 1.7 | Bhattacharjee, D., *Superlinear Lower Bounds for Unambiguous Circuits and Integer Tensor Networks* | `paper2/` in the repository | **[verified]** as a directory; the paper itself is not in it | The 28-theorem second development; it cites Preprints v2 |
| 1.8 | The author | ORCID 0000-0003-0466-750X; listed affiliations "Formerly, Electro-Gravitational Space Propulsion Laboratory (EGSPL), Bhubaneswar, Odisha" and "Formerly, University of Calcutta (Heramba Chandra College)"; contact egspl@proton.me | **[verified]** from `.zenodo.json` and `CITATION.cff` | Attribution, and the "Open Gluon and Anaxia" acknowledgement |

---

## 2. The 2026 results that the artifact rests on and interprets

| # | Source | Identified by | Retrieved | Supports |
|---|---|---|---|---|
| 2.1 | OpenAI, *The Exponential Time Hypothesis is False*, 67 pp, 40,161 words | OpenAI Math Release preprint, dated 17 October, revised 25 October 2026; announced 26 October 2026 at 20:52 UTC; `github.com/openai/math`, `preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf`, 887,884 bytes; **text extracted and vendored at `artifact/eth_paper.txt`** | **[verified]** — read directly | The definition of NSETH (1.1.1); Theorem 1.1's refutation of ETH, SETH, Gap-ETH and NSETH; the sentence at 1.1.3 that the refutation "removes one basis for the hardness claims above"; the OVC example | The counting algorithm; the fixed-density bound; the tensor-network contraction theorem D.1; Corollary 1.4 (the first superlinear lower bound for E^NP) |
| 2.2 | Anthropic, *A 2^o(n) Time Algorithm for 3-SAT*, 49 pp | dated 26 October 2026; released 27 October 2026 at 03:07 UTC | **[verified]** as above | The independent ETH refutation; the Lean development over Mathlib's multi-stack Turing machines |
| 2.3 | OpenAI, "Working with academic communities to build scientific understanding" | openai.com, 26 October 2026 | **[verified]** | The announcement; the finding dates (16 October natural-language, 17 October Lean); the review group of Impagliazzo, Paturi and Williams; the commitment to fund a conference |
| 2.4 | Impagliazzo, R., Paturi, R., Williams, R., "ETH Refutation: Examination and Discussion" | `ethdiscussion.blog`, 26 October 2026 | **[verified]** via the artifact's bibliography and secondary reporting | The open examination; "Our involvement should not be taken as certification of the claim" |
| 2.5 | Anthropic, *VP ≠ VNP over every field*, 70 pp, credited to "Claude (Anthropic)" | `github.com/anthropics/formal-math`, folder `vp-vnp/`, committed 23 November 2026 at 20:04 UTC, merged as 11b6c7e; **PDF retrieved and vendored at `artifact/labs/anthropic_vp_vnp_paper.pdf`**, SHA-256 `882f5eefb1e067cc8c99ddfe660c10d1d67f9fcee7b69364bd0bab06c0c1f97c`, text extracted alongside; folder `README.md` retrieved verbatim from `raw.githubusercontent.com` | **[verified] — read directly, 29 November 2026** | The abstract; Theorem 1.1 (`thm_allfields`) and Corollary 1.2 (`cor_allclasses`); Theorem 1.4 (`thm_approx`) on border computation and Definition 1.3 (`def_approx`); the prior general-circuit record of Strassen and Baur--Strassen, $\Omega(n\log d)$, and $\Omega(m^2\log m)$ for `PERM_m`; the barriers discussion (rank methods, algebraic natural proofs, relativization and algebrization "not analysed"); the GCT consequence and the note that it is **the one numbered statement not formalised in Lean**; the exact P vs NP passage and Bürgisser [Bür00b] | The proof itself: it is in the appendix, and the appendix has not been audited |
| 2.5a | Anthropic, `vp-vnp/README.md` | `raw.githubusercontent.com/anthropics/formal-math/main/vp-vnp/README.md` | **[verified] — read verbatim** | "This does not settle P vs NP"; "Both were written by AI models, and no human mathematician has checked the proof"; the instruction to read `Statement.lean` first, with "Lean checks the proofs, but no machine checks that this file says what is claimed"; Appendix Q as the table of numbered statements; the Comparator configuration with a second kernel, nanoda | — |
| 2.6 | OpenAI, *VP and VNP are different*, 30 pp, credited to "OpenAI" | `github.com/openai/math`, `preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf`; **retrieved and vendored at `artifact/labs/openai_vp_vnp_paper.pdf`**, SHA-256 `a5c07d8591d5d5cd93620c429e4ba4f9e86cf0ff5b6c3a5f213d36edcd94e811`, PDF creation timestamp 24 November 2026 00:49:29 UTC; `history.md` and `README.md` retrieved verbatim | **[verified] — read directly, 29 November 2026** | The abstract: the border bound `exp(Ω((log n)^{5/4}))`; Theorem 1.1 (separation) and Corollary 1.2 (projection completeness; determinantal complexity; exclusion of the padded permanent from the determinant orbit closure); the two obstacles named in the abstract — "the rigidity of tensor networks priced in Euclidean space" and "the ability to diagonalize even against degenerating nonuniform circuits by replaying their computations inside a wire budget"; **the 30-page paper contains no mention of P vs NP, P/poly or Boolean circuits at all**; `history.md`: "VP and VNP are different. This result was obtained on November 6, 2026", filed under November 23, and the 24 November entry that the two later papers "subsume the results of *VP and VNP are different*, released November 23" | The proof itself |
| 2.6a | Bürgisser, P., "Cook's versus Valiant's hypothesis" | *Theoretical Computer Science* **235**(1): 71--88, 2000; DOI 10.1016/S0304-3975(99)00183-8; verified against the ACM Digital Library record and the publisher's PDF | **[verified] — read in the publisher's PDF** | Theorem 1.1 and Corollary 1.2: if Valiant's hypothesis is false over a field of characteristic zero then, under GRH, NC³/poly = P/poly = NP/poly = PH/poly and #P/poly = FP/poly; over a finite field of characteristic p, PH collapses to the second level. This is the load-bearing citation behind the Anthropic paper's claim that "no implication in the other direction is known" | — |
| 2.7 | OpenAI, *Euclidean tensor geometry and its applications to complexity and combinatorics*, seven papers | 24 November 2026, superseding 2.6 | **[verified]** via the repository changelog and the artifact's bibliography | VF ⊊ VBP ⊊ VP ⊊ VNP over every field; ω = 9/4 exactly over every field; integer multiplication in n(log n)^{1/2+o(1)}; the Erdős–Rado fixed-petal sunflower conjecture |
| 2.8 | Sutherland, A. (MIT), "RH Lean proof: verification files" | `math.mit.edu/~drew/grh/`, last updated 2026-11-21 12:55 UTC | **[verified]** | The check-by-check verification record; the provenance block whose archive SHA-256 matches the one this project computes |

---

## 3. The frontier the artifact positions itself against

| # | Source | Identified by | Supports |
|---|---|---|---|
| 3.1 | Li, J., Yang, T., *3.1n − o(n) circuit lower bounds for explicit functions* | STOC 2022, pp. 1180–1193, DOI 10.1145/3519935.3519976; **[to verify]** from the publisher record | The best general-circuit lower bound the artifact cites |
| 3.2 | Mishra, O. S., Santhanam, R., *An Explicit 3.5n − o(n) Size Lower Bound against General Boolean Circuits* | ECCC TR26-260, 19 October 2026 | The improvement the artifact does not cite — finding C1 |
| 3.3 | Chukhin, N., Gajulapalli, K., Golovnev, A., Mihajlin, I., *A Little Derandomization Goes a Long Way: Unconditional Circuit Lower Bounds using Low-Degree PIT* | arXiv:2611.07972, 5 November 2026; **[verified]** through the arXiv API | The first superlinear general-circuit lower bound, c·n√log N for E^NP |
| 3.4 | Li, X., Zhong, Y., *Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness* | arXiv:2610.27127, 19 October 2026; **[verified]** | Håstad's depth-3 barrier broken: 2^{Ω_d((n log n)^{1/(d−1)})} |
| 3.5 | Carmosino, M., Dang, N., Jackman, T., *Convergent Gate Elimination and Constructive Circuit Lower Bounds* | arXiv:2602.17942, 20 February 2026; **[verified]** | Gate elimination is the only method for unrestricted explicit functions, and it "relies on a small constant number of substitutions" |
| 3.6 | *ETH is Dead, Long Live SH* | arXiv:2611.02650, 5 November 2026; **[verified]** | Stearns–Hunt's Satisfiability Hypothesis survives and is equivalent to Weak ETH; the "mathpocalypse" framing |
| 3.7 | Vassilevska Williams, V., Zamir, O., *The k-Clique hypothesis is dead, for good* | arXiv:2611.09764, November 2026; **[verified]** | A further conjecture falling in the same wave |
| 3.7c | OpenAI, *Beyond the square-root exponent for depth-three Boolean circuits* | OpenAI Math Release preprint, 23 September 2026; **[verified]** | The first break of the depth-three barrier |
| 3.7d | Li, X., Zhong, Y. — *Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness* — see 3.4; and Chukhin (2026), 2^{Ω_d((n log n / log log n)^{1/(d−1)})} | see 3.3, 3.4 | The three-step improvement of Håstad's exponent, all of it absent from the audited paper's survey (§4.3) |
| 3.7e | Bhattacharjee, D., *Subexponential weighted counting and exact optimisation* | Hexagon preprint, cited in the audited paper as [BhaHex26] | The author's own follow-up on the algorithmic consequences of the ETH refutation |
| 3.7b | Chukhin, N., Kulikov, A. S., Mihajlin, I., Smirnova, A., *Conditional Complexity Hardness: Monotone Circuit Size, Matrix Rigidity, and Tensor Rank* | STACS 2026, LIPIcs vol. 364, pp. 28:1-28:21, DOI 10.4230/LIPIcs.STACS.2026.28; earlier ECCC TR25-038; **[verified]** | The conditional results of the surrounding literature, and the ones the 2026 ETH and #ETH claims bear on directly. **These are not the paper under audit's results** |
| 3.8 | Pass, R., *Matrix Multiplication from Polynomial Packings* | arXiv:2610.28627, 20 October 2026 (v2 30 October); **[verified]** | An independent constructive proof that ω ≤ 9/4 |
| 3.9 | Lü, H., *Polynomial Separation of a Shared Tensor Leg and Matrix Multiplication in Arbitrary Characteristic* | arXiv:2610.18914, 12 October 2026; **[verified]** | The same bound in every characteristic |
| 3.10 | *Formalizing PARITY Circuit Lower Bounds in Lean* | arXiv:2609.24188, 21 September 2026; **[verified]** | Håstad's bound already formalised in Lean — the prior art that constrains what a Lean artifact can add |

---

## 4. The status of P vs NP itself

| # | Source | Identified by | Retrieved | Supports |
|---|---|---|---|---|
| 4.1 | Clay Mathematics Institute, P vs NP | `claymath.org/millennium-problems/p-vs-np/`, marked **Unsolved** | **[verified]** 28 November 2026 | That the problem is one of the seven Millennium Prize Problems and is still listed unsolved |
| 4.2 | Arthanari, T. S., *Lean 4 Machine-Verified Proof of P = NP via the Pedigree Polytope Membership Problem* | arXiv:2606.03194, 2 June 2026; **[to verify]** | A P = NP claim that has drawn no acceptance — the precedent for what such a claim is worth |
| 4.3 | OpenAI, *The Unique Games Theorem* | September 2026; **[to verify]** | A second claim awaiting expert review |

---

## 5. The classical literature

Carried from the artifact's bibliography. Each is **[to verify]** against a publisher
record before it is quoted in our own text.

Cook (1971), Levin (1973), Karp (1972) — NP-completeness. Edmonds (1965) and Gödel's
1956 letter (in Sipser 1992) — the anticipation. Shannon (1949) — counting.
Baker–Gill–Solovay (1975) — relativization. Razborov–Rudich (1997) — natural proofs.
Aaronson–Wigderson (2009) — algebrization. Chen–Hirahara–Oliveira–Pich–Rajgopal–
Santhanam (2022) — the locality barrier. Williams (2010, 2013, 2014) — the algorithmic
method, *Improving exhaustive search implies superpolynomial lower bounds*, and the
ACC⁰ result. Impagliazzo–Paturi (2001) and Impagliazzo–Paturi–Zane (2001) — ETH and
the sparsification lemma. Impagliazzo–Kabanets–Wigderson (2002) — the easy-witness
lemma. Zak (1983) — the nondeterministic hierarchy. Jahanjou–Miles–Viola (2018) — the
local reduction. Schnorr (1980), Blum (1984), Find–Golovnev–Hirsch–Kulikov (2023),
Golovnev–Hirsch–Knop–Kulikov (2018), Golovnev–Kulikov–Smal–Tamaki (2018) — gate
elimination. Håstad (1986, 1998), Yao (1985), Rossman (2008), Razborov (1987),
Smolensky (1987), Alon–Boppana (1987), Tardos (1988) — the bounded-depth and monotone
results. Valiant (1977, 1979) — graph-theoretic method, and VP and VNP. Chen, Hirahara
and Ren (2024) with Li (2024) — the S₂E result. Cai (2007) — the class inclusions.
Gasarch (2019) — the researcher poll: 88% expected P ≠ NP in 2019, 83% in 2012, 61% in
2002.

---

## 6. Competing books

| Title | Author | Publisher and year | Length | Position |
|---|---|---|---|---|
| *The Golden Ticket: P, NP, and the Search for the Impossible* | Lance Fortnow | Princeton University Press, 2013 | 162 pp | The lay introduction, and the one it is our job to supersede. Aaronson notes it never formally defines P and NP |
| *P, NP, and NP-Completeness: The Basics of Computational Complexity* | Oded Goldreich | Cambridge University Press, 2010; ISBN 9780521122542 | 216 pp | Focused on the question; graduate level |
| *Computational Complexity: A Conceptual Perspective* | Oded Goldreich | Cambridge University Press, April 2008; ISBN 9780521884730 | 632 pp | The philosophical framing |
| *The Nature of Computation* | Moore, C., Mertens, S. | Oxford University Press, 2011 | 900+ pp | The graduate tour that starts with P and NP-completeness |
| *P = NP* (survey, free PDF) | Scott Aaronson | `scottaaronson.com/papers/pnp-kindle.pdf` | ~90 pp | The best single technical survey for a reader with background |
| *Quantum Computing Since Democritus* | Scott Aaronson | — | — | Popular-technical; the complexity of computation for a general reader |
| *Computational Intractability: A Guide to Algorithmic Lower Bounds* | Demaine, Gasarch, Hajiaghayi | MIT Press, 20 October 2026 | — | A sequel to Garey–Johnson; lower bounds problem by problem. The only 2026 title, and graduate level |
| *Mathematics of the Impossible: The Complexity of Computation* | Emanuele Viola | Cambridge University Press, expected July 2027 | — | A popular book arguing **P = NP**, from the minority camp. Not yet published |
| *What is the P vs NP problem?* | Ramaswami Mohandoss | self-published, 22 June 2022 | — | A plain-language walkthrough; no field coverage |

---

## 7. Sources used only as pointers, never as support for a technical claim

New Scientist, Interesting Engineering, 36kr, runtimewire, BlockEdge, aiprovedwhat,
ransomnews, onebullex, technology.org, aitoolsreview, madrobot.blog, epyhia,
santageai, officechai, mlq.ai, thereisaitoolforthat, aiera.blog, shiftdelete,
postcutoff, mindstudio.ai, briefs.co, forecast.agenticlearning.ai, vlibeMathLab,
Cairn Commons, kingy.ai, papex.org, qed.bot, gravitypersists, gravitypersists.github.io,
lilting.ch, computerweekly, aiera — used only to locate primary sources or to
establish a public-record fact such as a commit timestamp. Every technical statement
in the book rests on an item in sections 1–5.
