# 1.02 ms on DBpedia and a 36 ms tail on arXiv

We changed our Primitive CUDA path so a single request refines the one real query in the GPU layout. On about 51,000 DBpedia embeddings, it went from **87.45 ms to 1.02 ms p95**. Faiss GPU Flat came in at **2.33 ms p95** on the same RTX 5060. The candidate and Faiss both matched exact top-10 on every held-out DBpedia query.

Then we tried the same path on arXiv. It had a **1.05 ms median**, but the same **17 of 192 queries** took over 20 ms in each of three passes. That pushed p95 to **35.97 ms**. Faiss GPU Flat held **0.89 ms p95**.

Those 17 queries are the next profiling fixture. A clean median can hide a slow path that your users keep hitting.

| Full corpus | Primitive single-query p95 | Faiss GPU Flat p95 | Recall@10 for both |
|---|---:|---:|---:|
| DBpedia, 50,952 × 1,536 | 1.023 ms | 2.327 ms | 100% |
| arXiv, 50,000 × 768 | 35.968 ms | 0.892 ms | 100% |

One warm client on Windows and WSL. Per corpus we used 192 held-out queries, three timed passes, and exhaustive FP64 squared Euclidean search as the reference.

[DBpedia embeddings](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-small-1536-100K) · [arXiv embeddings](https://huggingface.co/datasets/lkuffo/arxiv-papers-gte-embeddings) · [Published measurements](../measurements.csv)
