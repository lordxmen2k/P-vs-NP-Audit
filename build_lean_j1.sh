#!/bin/sh
# Rebuild the audited Lean development with a single job, so that only one
# Lean process is resident at a time. The first attempt ran two workers and
# was killed: two processes at ~1.7 GB each inside a 3 GB cgroup.
export PATH="/workspace/rr/.elan/bin:$PATH"
export ELAN_HOME=/workspace/rr/.elan
export LEAN_NUM_THREADS=1
cd "$(dirname "$0")/artifact/PvsNP/lean"
echo "=== build (-j1) ==="
lake build -j1 2>&1 | tail -40
echo "=== axiom audit ==="
lake env lean audit.lean > /workspace/pvnp-book/artifact/audit_reproduced.out 2>&1
wc -l /workspace/pvnp-book/artifact/audit_reproduced.out
