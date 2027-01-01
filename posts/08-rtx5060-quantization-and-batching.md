# Batch size and retrieval performance on the RTX 5060

Increasing the Faiss GPU Flat FP32 batch size from 1 to 32 reduced gross energy per query by 93.6% on arXiv and 93.3% on DBpedia. Throughput increased on both corpora. The 95th percentile of batch service time rose from 0.862 to 1.336 ms on arXiv and from 1.362 to 2.176 ms on DBpedia.

| Full corpus | Route | Batch | p95 service | Queries/s | Gross mJ/query |
|---|---|---:|---:|---:|---:|
| arXiv | Faiss GPU Flat FP32 | 1 | 0.862 ms | 1,354 | 91.63 |
| arXiv | Primitive fused CUDA graph | 1 | 0.602 ms | 1,885 | 70.21 |
| arXiv | Faiss GPU Flat FP32 | 32 | 1.336 ms | 28,410 | 5.87 |
| DBpedia | Faiss GPU Flat FP32 | 1 | 1.362 ms | 873 | 158.01 |
| DBpedia | FP16 Faiss shortlist with FP64 refinement of 32 candidates | 1 | 1.008 ms | 1,168 | 122.01 |
| DBpedia | Faiss GPU Flat FP32 | 32 | 2.176 ms | 16,961 | 10.65 |

Each row summarizes three measurement windows at full eligibility. Throughput and p95 are medians of the corresponding window statistics. Energy per query is the sum of CPU-package and GPU-board joules across the three windows divided by the total number of completed queries.

The test used 50,000 arXiv vectors with 768 dimensions and 50,952 DBpedia vectors with 1,536 dimensions. Each corpus had 192 held-out queries. The full experiment also tested fixed subsets with 10% and 50% eligibility.

All six configurations in the table returned the same top-ten sets as exhaustive FP64 search on every query. At 10% eligibility on arXiv, the CUDA device-merge implementation returned the correct sets but changed their order in two of three windows. Several reduced-precision and partial-coordinate methods missed neighbors in the initial screening.

The benchmark ran on an RTX 5060 and Ryzen 7 8745HX under Windows and WSL, with four logical CPUs assigned to the container. Timings include query upload and return of result IDs. The measurements exclude index construction, warmup and waiting for queries to form a batch.

[Retrieval under concurrent writes](07-memory-under-ingest.md) · [All 54 confirmation windows](08-rtx5060-confirmation.csv) · [All 126 screening cells](08-rtx5060-screen.csv) · [arXiv embeddings](https://huggingface.co/datasets/lkuffo/arxiv-papers-gte-embeddings) · [DBpedia embeddings](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-small-1536-100K)
