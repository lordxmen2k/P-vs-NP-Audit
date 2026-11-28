#!/bin/sh
# Wait for the in-flight GT compile, then run the resumable verification.
D=/workspace/pvnp-book/artifact/PvsNP/lean/.lake/build/lib/lean/PvsNP
i=0
while [ ! -f "$D/GT.olean" ] && [ $i -lt 120 ]; do sleep 30; i=$((i+1)); done
if [ -f "$D/GT.olean" ]; then
  echo "GT present at $(date -u +%H:%M:%S); launching verification" >> /workspace/pvnp-book/artifact/chain.log
  cd /workspace/pvnp-book && sh artifact/verify_lean.sh
else
  echo "GT still absent after 60 minutes" >> /workspace/pvnp-book/artifact/chain.log
fi
