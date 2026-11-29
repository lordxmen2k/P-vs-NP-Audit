#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an \\idx{entry} immediately after it, which is the house
convention (the mark prints nothing in the text and records the page).

Idempotent: a term already marked in a file is skipped.
"""
import re, glob, sys

# (index entry, regex) -- the regex must match plain prose, not commands.
TERMS = [
    ("Ajtai", r"\bAjtai\b"),
    ("Algebrization", r"\balgebrization\b"),
    ("Anthropic", r"\bAnthropic\b"),
    ("Arithmetic circuit", r"arithmetic circuit"),
    ("Axiom audit", r"axiom audit"),
    ("Berkowitz", r"\bBerkowitz\b"),
    ("Bhattacharjee", r"\bBhattacharjee\b"),
    ("Border complexity", r"border complexity"),
    ("Bürgisser", r"\bBürgisser\b"),
    ("Certificate", r"\bcertificates?\b"),
    ("Challenge file", r"challenge file"),
    ("Checksum", r"SHA-256"),
    ("Chukhin", r"\bChukhin\b"),
    ("Comparator", r"\bComparator\b"),
    ("Cook--Levin", r"Cook--Levin"),
    ("Cook, Stephen", r"\bCook\b"),
    ("Counting algorithm", r"counting algorithm"),
    ("Crossref", r"\bCrossref\b"),
    ("Decision problem", r"decision problem"),
    ("Depth, bounded", r"bounded depth|constant depth"),
    ("Equality tree", r"equality tree"),
    ("ETH", r"\bETH\b"),
    ("Explicit function", r"explicit function"),
    ("Fan-in", r"\bfan-in\b"),
    ("Formalisation", r"\bformalisation\b"),
    ("Gate elimination", r"gate elimination"),
    ("Geometric complexity theory", r"[Gg]eometric complexity theory"),
    ("Håstad", r"Håstad"),
    ("Impagliazzo", r"\bImpagliazzo\b"),
    ("Input-oblivious", r"input-oblivious"),
    ("Jahanjou--Miles--Viola", r"Jahanjou"),
    ("Julia", r"\bJulia\b"),
    ("Kernel", r"\bkernel\b"),
    ("Karp", r"\bKarp\b"),
    ("Lean", r"\bLean\b"),
    ("Levin", r"\bLevin\b"),
    ("Li--Yang", r"Li and Yang"),
    ("Li--Zhong", r"Li and Zhong"),
    ("Linear barrier", r"linear barrier"),
    ("Local reduction", r"local reduction"),
    ("Locality barrier", r"\blocality\b"),
    ("Mathlib", r"\bMathlib\b"),
    ("Mishra--Santhanam", r"Mishra and Santhanam"),
    ("Mode", r"\bmodes\b"),
    ("Mulmuley--Sohoni", r"Mulmuley and Sohoni"),
    ("Natural proof", r"natural proof"),
    ("Nonuniform", r"\bnonuniform\b"),
    ("NP", r"\bNP\b"),
    ("NSETH", r"\bNSETH\b"),
    ("OpenAI", r"\bOpenAI\b"),
    ("Oracle", r"\boracles?\b"),
    ("Packing", r"\bpacking\b"),
    ("Permanent", r"\bpermanent\b"),
    ("Polynomial time", r"polynomial time"),
    ("Preprints", r"\bPreprints\b"),
    ("Priority race", r"\bpriority\b"),
    ("Proof assistant", r"proof assistant"),
    ("Relativization", r"\brelativization\b"),
    ("Review", r"\breview\b"),
    ("Rossman", r"\bRossman\b"),
    ("Ryser", r"\bRyser\b"),
    ("SAT", r"\bSAT\b"),
    ("SETH", r"\bSETH\b"),
    ("Sparsification lemma", r"sparsification lemma"),
    ("Shannon", r"\bShannon\b"),
    ("Statement file", r"statement file"),
    ("Strassen", r"\bStrassen\b"),
    ("Subexponential", r"\bsubexponential\b"),
    ("Sutherland", r"\bSutherland\b"),
    ("Tensor network", r"tensor network"),
    ("Tensor contraction", r"\bcontraction\b"),
    ("Time hierarchy", r"time hierarchy"),
    ("Trust boundary", r"trust boundary"),
    ("Two-adic", r"two-adic"),
    ("Unambiguous circuit", r"unambiguous circuit"),
    ("Valiant", r"\bValiant\b"),
    ("Valiant's conjecture", r"Valiant's conjecture"),
    ("Valuation", r"\bvaluation\b"),
    ("VNP", r"\bVNP\b"),
    ("VP", r"\bVP\b"),
    ("Williams", r"\bWilliams\b"),
    ("Wire", r"\bwires?\b"),
    ("Witness", r"\bwitnesses?\b"),
    ("Yao", r"\bYao\b"),
    ("Yannakakis", r"\bYannakakis\b"),
    ("Zenodo", r"\bZenodo\b"),
    ("Zero-one program", r"zero-one program"),
    ("#ETH", r"\\#\\mathrm\{ETH\}|\\#ETH"),
    ("\#P", r"\\#\\mathrm\{P\}"),
]

SKIP = re.compile(r"\\(code|texttt|path|label|ref|cite|idx)\{")
HEADING = re.compile(r"\\(?:sub)*section\{|\\chapter\{|\\caption\{|\\title\{")


def already_marked(text, entry):
    return ("\\idx{%s}" % entry) in text


def mark_file(path, dry=False):
    src = open(path, encoding="utf-8").read()
    out = src
    added = 0
    for entry, pattern in TERMS:
        if already_marked(out, entry):
            continue
        rx = re.compile(pattern)
        pos = 0
        while True:
            m = rx.search(out, pos)
            if not m:
                break
            # never inside a heading, a caption or a title: those go into
            # the PDF bookmark and into the table of contents
            line_start = out.rfind("\n", 0, m.start()) + 1
            if HEADING.search(out[line_start:m.start()]):
                pos = m.end()
                continue
            # do not mark inside a macro argument we care about
            prefix = out[max(0, m.start() - 40):m.start()]
            if SKIP.search(prefix) and not prefix.rstrip().endswith("\\"):
                pos = m.end()
                continue
            out = out[:m.end()] + "\\idx{%s}" % entry + out[m.end():]
            added += 1
            pos = m.end() + len("\\idx{%s}" % entry)
            break  # one mark per file per term
    if added and not dry:
        open(path, "w", encoding="utf-8").write(out)
    return added


def main():
    dry = "--dry" in sys.argv
    total = 0
    for path in sorted(glob.glob("source/chapters/ch*.tex")):
        n = mark_file(path, dry)
        if n:
            print("%-34s %3d marks" % (path, n))
        total += n
    print("total marks:", total)


if __name__ == "__main__":
    main()
