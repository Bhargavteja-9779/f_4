#!/bin/bash
# Amendment A10 item 1: ESM2-150M/650M in E3 (embeddings in one process to avoid cache-write races, then A6 and S-A8 runs).
cd "$(dirname "$0")/.."; export PYTHONPATH=src OMP_NUM_THREADS=2
python -c "from rprot import e3v2, e2_cv; s=e3v2.subset(); e2_cv.feats(s,'esm150m_lr'); e2_cv.feats(s,'esm650m_lr'); print('A10 embeddings cached', len(s))"
python -m rprot.e3v2 esm150m_lr esm650m_lr &
E3_DROP_DOMINANT=1 python -m rprot.e3v2 esm150m_lr esm650m_lr &
wait; echo A10_ESM_DONE
