#!/bin/sh
# Rebuild the audited Lean development one module at a time.
#
# The first attempt let lake run two workers, and the two Lean processes
# together reached ~3.4 GB inside a 3 GB cgroup and were killed. Building
# module by module keeps one Lean process resident at a time.
export PATH="/workspace/rr/.elan/bin:$PATH"
export ELAN_HOME=/workspace/rr/.elan
export LEAN_NUM_THREADS=1
cd "$(dirname "$0")/artifact/PvsNP/lean"
for m in GT Circuit Blocks Valuation Transfer Constants; do
  echo "=== building PvsNP/$m ==="
  lake build "PvsNP/$m.lean:o" 2>&1 | tail -6
  echo "--- $m done at $(date -u +%H:%M:%S), rss now: $(free -m | awk 'NR==2{print $3}')MB ---"
done
echo "=== building PvsNP (root) ==="
lake build 2>&1 | tail -8
echo "=== axiom audit ==="
lake env lean audit.lean > /workspace/pvnp-book/artifact/audit_reproduced.out 2>&1
echo "audit lines: $(wc -l < /workspace/pvnp-book/artifact/audit_reproduced.out)"
