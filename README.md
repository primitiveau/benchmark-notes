# Primitive benchmarks

[**Browse all 50 results**](fifty/README.md) · [Download the numbers](fifty/measurements.csv) · [How we measured them](fifty/METHODS.md)

We ran [10,000 searches on an RTX 5060](fifty/receipts/01.md) in 24.84 ms, [packed a billion bytes of Wikipedia](fifty/receipts/07.md) into 135.4 MB and [taught a tiny flight controller](fifty/receipts/10.md) to clear 256 courses it had never seen.

## Lab notes

| Post | Result |
|---|---|
| [10,000 exact SIFT1M queries in 27 ms](posts/01-sift1m-exact-search.md) | RTX 5060 batch search against Faiss FP32, FP16, and cuVS CAGRA |
| [1.02 ms on DBpedia and a 36 ms tail on arXiv](posts/02-dbpedia-and-arxiv.md) | Same exact search contract, very different tails |
| [Grayscale on an RTX PRO 6000](posts/03-gpu-mode-grayscale.md) | Device time and complete host return on a GPU MODE fixture |
| [EratMedium alignment in Primesieve 13.0](posts/04-primesieve.md) | At 10¹³, the lower median in the interleaved series did not persist across both run orders |
| [The order we pack files matters](posts/05-silesia-archive.md) | Silesia encode and byte-verified restore, with archive size held fixed for the lead comparison |
| [337 MiB for Primitive Air in WebXPRT](posts/06-browser-memory.md) | Official suite scores alongside private resident RAM |
| [Why Qdrant stayed opt-in](posts/07-memory-under-ingest.md) | The local Memory scorer led on latency and energy under concurrent writes |
| [Exact retrieval on the RTX 5060 at batch size one and 32](posts/08-rtx5060-quantization-and-batching.md) | Three repeated windows per route and eligibility band, with accuracy, service time and energy |

[Download the measurements used in these posts](measurements.csv). These are local results on the stated machines and fixtures. The CSV identifies the metric and timing boundary for each row.
