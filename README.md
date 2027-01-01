# Primitive benchmarks

[50 results by subject](fifty/README.md) · [145 comparisons](fifty/measurements.csv) · [Methods and verification](fifty/METHODS.md)

| Selected experiment | Result |
|---|---|
| [SIFT1M exact search](fifty/receipts/01.md) | 24.84 ms for 10,000 queries on an RTX 5060, compared with 465.17 ms for Faiss GPU FlatL2 FP32 in the same process. |
| [Lossless compression of enwik9](fifty/receipts/07.md) | The LT33 package contained 135,407,770 bytes including decoder source. All 1,000,000,000 input bytes were recovered exactly. |
| [Flight control in simulation](fifty/receipts/10.md) | The 49-parameter controller and the reference pilot each completed all 256 held-out courses. |

## Lab notes

| Experiment | Observation |
|---|---|
| [SIFT1M batch search on the RTX 5060](posts/01-sift1m-exact-search.md) | Primitive fused CUDA and Faiss GPU Flat FP32 both achieved 100% tie-aware Recall@10. Batch times were 26.18–27.35 ms and 458.48–473.21 ms, respectively. |
| [Single-query latency on DBpedia and arXiv](posts/02-dbpedia-and-arxiv.md) | With single-slot refinement, p95 latency was 1.023 ms on DBpedia and 35.968 ms on arXiv. |
| [GPU MODE grayscale conversion](posts/03-gpu-mode-grayscale.md) | The fused vector kernel reduced median device time by 79.0% and end-to-end time by 3.5% relative to the upstream implementation. |
| [EratMedium alignment in Primesieve 13.0](posts/04-primesieve.md) | The ¾ cutoff had a 7.32% lower median sieve time in the interleaved series. The faster build differed between the two follow-up pairs. |
| [File scheduling on Silesia](posts/05-silesia-archive.md) | With four workers, scheduling the largest files first reduced median archive and restore time by 11.76%. |
| [Primitive Air memory use and browser scores](posts/06-browser-memory.md) | Air used 337 MiB and Chrome used 1,145 MiB after WebXPRT 5. Scores were 96 and 99, respectively. |
| [Primitive Memory under concurrent writes](posts/07-memory-under-ingest.md) | With 96 readable records, p95 latency was 4.52 ms for local scoring and 12.50 ms for Qdrant exact REST. |
| [Batch size and retrieval performance on the RTX 5060](posts/08-rtx5060-quantization-and-batching.md) | Faiss batches of 32 reduced energy per query by 93.3–93.6% and increased p95 service time. |
| [Tiled convolution on GPU MODE](posts/09-gpu-mode-convolution.md) | Public time fell from 2,556.231 to 3.942 ms on A100, from 75.263 to 22.647 ms on H100 and from 60.557 to 19.883 ms on B200. |

[Measurements for experiments 1–7](measurements.csv) · [Primesieve runs](posts/04-primesieve-runs.csv) · [RTX 5060 screening results](posts/08-rtx5060-screen.csv) · [RTX 5060 repeat measurements](posts/08-rtx5060-confirmation.csv) · [GPU MODE convolution runs](posts/09-gpu-mode-convolution.csv)
