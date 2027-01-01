# 10,000 exact SIFT1M queries in 27 ms on an RTX 5060

We ran the same batch of 10,000 queries against a million SIFT vectors on an RTX 5060. Our fused CUDA path finished in **26.18–27.35 ms** across two sessions and two orderings. Faiss GPU Flat FP32 took **458.48–473.21 ms** for the same work. Both hit **100% tie-aware Recall@10**.

The fastest cuVS CAGRA setting came in at **23.78–25.32 ms** with **about 97.7% Recall@10**. That’s a useful trade-off when approximate results are acceptable. We wanted to see where the exact path could land on a desktop card.

| Route | Batch time | Tie-aware Recall@10 |
|---|---:|---:|
| Primitive fused exact | 26.18–27.35 ms | 100% |
| Faiss GPU Flat FP32 | 458.48–473.21 ms | 100% |
| Faiss GPU Flat FP16 | 539.20–551.48 ms | 99.758% |
| cuVS CAGRA, fast setting | 23.78–25.32 ms | 97.709–97.754% |

These are warm, full-batch host-request timings on Windows and WSL. SIFT1M has integer-valued descriptors stored as floats. The [DBpedia and arXiv run](02-dbpedia-and-arxiv.md) measures single queries on real text embeddings.

[SIFT1M dataset](http://corpus-texmex.irisa.fr/) · [Faiss GPU documentation](https://github.com/facebookresearch/faiss/wiki/Faiss-on-the-GPU) · [Published measurements](../measurements.csv)
