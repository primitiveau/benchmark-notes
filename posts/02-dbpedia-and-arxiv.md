# Single-query latency on DBpedia and arXiv

Restricting CUDA refinement to the active query slot reduced p95 latency on DBpedia from 87.452 to 1.023 ms. On arXiv, median latency fell from 38.245 to 1.049 ms. The same 17 of 192 arXiv queries exceeded 20 ms in all three passes with single-slot refinement.

| Corpus | Faiss GPU Flat p95 | Primitive 16-slot p95 | Primitive single-slot p95 |
|---|---:|---:|---:|
| DBpedia, 50,952 × 1,536 | 2.327 ms | 87.452 ms | 1.023 ms |
| arXiv, 50,000 × 768 | 0.892 ms | 39.652 ms | 35.968 ms |

All three implementations achieved 100% Recall@10 on both corpora against exhaustive FP64 search using squared Euclidean distance. A single client issued 192 held-out queries per corpus in each of three timed passes after warmup. The tests used an RTX 5060 on Windows and WSL.

[DBpedia embeddings](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-small-1536-100K) · [arXiv embeddings](https://huggingface.co/datasets/lkuffo/arxiv-papers-gte-embeddings) · [Published measurements](../measurements.csv)
