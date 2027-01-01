# Exact retrieval on the RTX 5060 at batch size one and 32

On two prepared embedding corpora, single-query CUDA routes reduced tail latency against Faiss GPU Flat FP32. Prepared Faiss batches of 32 delivered the most throughput and used about one fifteenth of the gross energy per query of the single-query Faiss control. Batching also increased service p95 on both corpora.

| Full corpus | Route | Batch | p95 service | Queries/s | Gross mJ/query |
|---|---|---:|---:|---:|---:|
| arXiv | Faiss GPU Flat FP32 | 1 | 0.862 ms | 1,354 | 91.63 |
| arXiv | Primitive fused CUDA graph | 1 | 0.602 ms | 1,885 | 70.21 |
| arXiv | Faiss GPU Flat FP32 | 32 | 1.336 ms | 28,410 | 5.87 |
| DBpedia | Faiss GPU Flat FP32 | 1 | 1.362 ms | 873 | 158.01 |
| DBpedia | FP16 Faiss shortlist with FP64 refinement of 32 candidates | 1 | 1.008 ms | 1,168 | 122.01 |
| DBpedia | Faiss GPU Flat FP32 | 32 | 2.176 ms | 16,961 | 10.65 |

Each route has three longer confirmation windows per corpus and eligibility band. The table uses median window p95 and throughput. Energy is total gross CPU-package and GPU-board joules divided by the number of completed queries across the three windows. The RTX 5060 and Ryzen 7 8745HX ran Windows and WSL with four logical CPUs available to the benchmark container. Windows include host query upload and ID return. Prepared batches exclude arrival queue time. Index construction and warmup take place before the timed window.

The fixtures have 50,000 arXiv vectors of dimension 768 and 50,952 DBpedia vectors of dimension 1,536. The panel repeats 192 held-out queries on the same prepared subset at 10%, 50%, and 100% eligibility. The oracle uses exhaustive FP64 squared Euclidean distance and allows tied neighbors at the tenth-place cutoff. The tabled routes each matched all 192 literal top-10 sets and returned stable ordered results in every confirmation window. At 10% arXiv, the CUDA device-merge candidate changed its ordered output in two of three windows, so it did not qualify. The screen also recorded misses for reduced precision and partial-coordinate shortlists.

These are local scoring measurements on prepared indexes. End-to-end Memory requests with access changes, writes and recovery are a separate workload. The local scorer remains the default for that workload. [Memory under ingestion](07-memory-under-ingest.md)

[All 54 confirmation windows](08-rtx5060-confirmation.csv) · [All 126 screening cells](08-rtx5060-screen.csv) · [arXiv embeddings](https://huggingface.co/datasets/lkuffo/arxiv-papers-gte-embeddings) · [DBpedia embeddings](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-small-1536-100K)
