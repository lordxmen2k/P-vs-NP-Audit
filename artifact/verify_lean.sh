#!/bin/sh
# Reproduce the audited artifact's axiom audit.
#
# Two constraints shape this script, both learned the hard way:
#
#  1. The container is periodically recycled, so anything outside the mounted
#     workspace is lost and any running job dies with it. Every output
#     therefore lives under /workspace, and the script is resumable: it skips
#     modules whose .olean already exists.
#
#  2. The build must run one Lean process at a time. Two workers reached
#     about 3.4 GB resident and were killed inside the 3 GB cgroup, and a
#     single worker with Lean's default heap ceiling thrashed in the collector.
#     Hence one module at a time, with -M 2600.
#
# The five modules below cover 39 of the 46 entries in the artifact's own
# audit.lean. The other seven come from PvsNP/Valuation.lean, whose theorems
# are proved by 'decide +kernel' and are by far the most expensive; that
# module is attempted separately and is not required for the 39.
#
# Usage: sh artifact/verify_lean.sh
set -u
export PATH="/workspace/rr/.elan/bin:$PATH"
export ELAN_HOME=/workspace/rr/.elan
export LEAN_NUM_THREADS=1

ROOT=/workspace/pvnp-book/artifact/PvsNP/lean
LOG=/workspace/pvnp-book/artifact/verify_lean.log
OUT=/workspace/pvnp-book/artifact
cd "$ROOT" || exit 1

# The import path, built from the packages as they sit in the workspace.
LP="$ROOT/.lake/build/lib/lean"
for p in .lake/packages/*/; do
  [ -d "$p/.lake/build/lib/lean" ] && LP="$LP:$p/.lake/build/lib/lean"
done
export LEAN_PATH="$LP"
mkdir -p .lake/build/lib/lean/PvsNP

say() { echo "$*" | tee -a "$LOG"; }

say "=== verification run $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="

# Warm the client page cache over the Mathlib artefacts. 'import Mathlib'
# performs thousands of small random reads, and on a network filesystem each
# one is a round trip; one sequential read of the same 3 GB costs about a
# minute and turns them into cache hits. Measured: 59 s for 3 GB.
say "  warming the page cache over the Mathlib artefacts..."
find .lake/packages/mathlib/.lake/build/lib/lean -name '*.olean' -exec cat {} + \
     > /dev/null 2>&1
say "  cache warm"

for m in GT Circuit Blocks Transfer Constants; do
  if [ -f ".lake/build/lib/lean/PvsNP/$m.olean" ]; then
    say "  skip $m (already built)"
    continue
  fi
  S=$(date +%s)
  say "=== $m  start $(date -u +%H:%M:%S) ==="
  lean -M 2600 -o ".lake/build/lib/lean/PvsNP/$m.olean" "PvsNP/$m.lean" \
        > "$OUT/mod_$m.log" 2>&1
  if [ -f ".lake/build/lib/lean/PvsNP/$m.olean" ]; then
    say "  OK $m in $(( $(date +%s) - S ))s"
  else
    say "  FAILED $m after $(( $(date +%s) - S ))s"
    tail -3 "$OUT/mod_$m.log" | tee -a "$LOG"
  fi
done

# The root module, importing only the five modules that exist.
cat > PvsNPNV.lean <<'LEOF'
import PvsNP.Circuit
import PvsNP.Blocks
import PvsNP.GT
import PvsNP.Transfer
import PvsNP.Constants
LEOF
S=$(date +%s)
say "=== PvsNPNV root  start $(date -u +%H:%M:%S) ==="
lean -M 2600 -o .lake/build/lib/lean/PvsNPNV.olean PvsNPNV.lean \
      > "$OUT/mod_root.log" 2>&1
[ -f .lake/build/lib/lean/PvsNPNV.olean ] \
  && say "  OK root in $(( $(date +%s) - S ))s" \
  || say "  FAILED root after $(( $(date +%s) - S ))s"

# The 39-entry audit: the artifact's own audit.lean minus the seven names
# that come from PvsNP/Valuation.lean.
python3 - <<'PEOF'
import re, pathlib
audit = pathlib.Path("audit.lean").read_text()
names = re.findall(r"#print axioms PvsNP\.(\w+)", audit)
val = pathlib.Path("PvsNP/Valuation.lean").read_text()
from_val = set(re.findall(r"(?:theorem|def)\s+(\w+)", val))
keep = [n for n in names if n not in from_val]
pathlib.Path("audit39.lean").write_text(
    "import PvsNPNV\n" + "\n".join(f"#print axioms PvsNP.{n}" for n in keep) + "\n")
PEOF

S=$(date +%s)
say "=== audit39  start $(date -u +%H:%M:%S) ==="
lean -M 2600 audit39.lean > "$OUT/audit39_reproduced.out" 2>&1
say "  audit39 lines: $(wc -l < "$OUT/audit39_reproduced.out")  in $(( $(date +%s) - S ))s"
say "=== done $(date -u +%H:%M:%S) ==="
