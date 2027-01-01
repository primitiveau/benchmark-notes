# SIFT1M batch search on the RTX 5060

Primitive fused CUDA and Faiss GPU Flat FP32 both achieved 100% tie-aware Recall@10 on SIFT1M. The fastest cuVS CAGRA configuration recorded the shortest batch times, with Recall@10 between 97.709% and 97.754%.

| Implementation | Time per 10,000 queries | Tie-aware Recall@10 |
|---|---:|---:|
| Primitive fused CUDA | 26.18–27.35 ms | 100% |
| Faiss GPU Flat FP32 | 458.48–473.21 ms | 100% |
| Faiss GPU Flat FP16 | 539.20–551.48 ms | 99.758% |
| cuVS CAGRA, fastest configuration tested | 23.78–25.32 ms | 97.709–97.754% |

The index contained one million integer-valued SIFT descriptors stored as floating-point vectors. Each of two sessions used the original query order and a permutation of the same queries. The ranges span both sessions and both query orders. Each timing covers a complete batch request after warmup on Windows and WSL.

[Single-query measurements on text embeddings](02-dbpedia-and-arxiv.md) · [SIFT1M dataset](http://corpus-texmex.irisa.fr/) · [Faiss GPU documentation](https://github.com/facebookresearch/faiss/wiki/Faiss-on-the-GPU) · [Published measurements](../measurements.csv)
