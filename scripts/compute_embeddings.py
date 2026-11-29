#!/usr/bin/env python3
"""Compute and cache ESM2 embeddings (unsupervised features) for all benchmark sequences."""
import sys; sys.path.insert(0, "src")
from rprot import sets, features
b = sets.load_benchmark()
for name, tag in [("facebook/esm2_t6_8M_UR50D", "esm8m"), ("facebook/esm2_t12_35M_UR50D", "esm35m")]:
    features.esm_embed(b.id.tolist(), b.seq.tolist(), model_name=name, tag=tag); print("done", tag, flush=True)
