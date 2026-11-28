#!/bin/sh
# Build the audited Lean development of the P vs NP wire-lower-bound paper
# and reproduce its axiom audit. Pinned by the artifact's own lean-toolchain.
set -e
export PATH="/workspace/rr/.elan/bin:$PATH"
export ELAN_HOME=/workspace/rr/.elan
cd "$(dirname "$0")/artifact/PvsNP/lean"
echo "=== toolchain ==="
elan toolchain install "$(cat lean-toolchain)"
lake exe cache get
echo "=== build ==="
lake build
echo "=== axiom audit ==="
lake env lean audit.lean | tee /workspace/pvnp-book/artifact/audit_reproduced.out
echo "=== diff against the checked-in transcript ==="
diff <(sed 's/ *$//' audit.out) <(sed 's/ *$//' /workspace/pvnp-book/artifact/audit_reproduced.out) && echo "IDENTICAL to the checked-in audit.out"
