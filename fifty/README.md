# Fifty benchmark results from Primitive

**10 December 2026 – 1 January 2027** · [Measurements](measurements.csv) · [JSON](results.json) · [How to check the numbers](METHODS.md)

An RTX 5060 searched a million SIFT vectors for 10,000 queries in **24.84 ms**. On deliberately duplicated data, the same search path won one run and lost another. [The first receipt](receipts/01.md) shows both.

We picked 50 findings from local work on search, AI systems, compression, computing and simulation. Each row links to the measurements, controls and limitations behind the headline. Several results share a study. The numbers describe specific test conditions and carry no official ranking.

### Three comparisons worth reading together

- **[Exact vector search](receipts/01.md)** and [the later CAGRA comparison](../posts/01-sift1m-exact-search.md). A slightly faster approximate route gave up some recall.
- **[A faster decoder](receipts/04.md)** and [the compatible decoder](receipts/39.md). Four workers saved 58.40% of decode time in one full trial. One worker saved 8.27% at the median on ten paired inputs. Zstandard won the full size and speed comparison.
- **[Memory with 384 readable entries](receipts/42.md)** and [memory with 96](../posts/07-memory-under-ingest.md). The faster backend changed with the workload.

### The collection

The order is editorial. Every multiplier is relative to its named control. For the small tests, check the workload before extrapolating.

| Receipt | Workload | Result | Reference |
|---|---|---:|---|
| [01](receipts/01.md) | Exact GPU search across a million vectors | **18.73×** speedup | Faiss 1.16.1 GPU FlatL2 FP32 |
| [02](receipts/02.md) | Selective filename search across 5.48 million files | **13.42×** speedup | Everything 1.4.1 live SDK |
| [03](receipts/03.md) | Finding coding skills in a catalogue of 26,262 | **95.65%** Recall@10 | BM25 |
| [04](receipts/04.md) | C40 decoded a billion bytes in 100.42 seconds | **−58.40%** decode time | Window |
| [05](receipts/05.md) | Finding sensitive spans on synthetic Nemotron-PII text | **82.50%** exact micro F1 | Token features alone |
| [06](receipts/06.md) | Retrieving every required memory session | **440/470** all evidence found | Session BM25 |
| [07](receipts/07.md) | One billion Wikipedia bytes restored exactly | **7.39∶1** compression ratio | 1 GB input, LT33 package |
| [08](receipts/08.md) | Exact top ten on DEEP vectors | **8.21×** speedup | Faiss FP32 FlatL2 |
| [09](receipts/09.md) | A checked SAT solution in 1.12 seconds | **−41.44%** time to checked model | EDA-Kissat-v2 |
| [10](receipts/10.md) | A 49-parameter pilot cleared every unseen course | **256/256** completed | Reference pilot |
| [11](receipts/11.md) | Finding 219,887 twin prime pairs | **9.15×** speedup | archive-iterator |
| [12](receipts/12.md) | A smaller reading budget for a local 2B model | **−93.08%** prompt tokens | 2B / full text / 640 |
| [13](receipts/13.md) | Reading 24 ranges from compressed Silesia files | **41.67×** speedup | Per-file Zstd 3 |
| [14](receipts/14.md) | Eliminating duplicate layout work | **8.82×** speedup | Original Air |
| [15](receipts/15.md) | A billion-byte decode with 5.29 MiB peak RSS | **−99.57%** peak decoder RSS | Original |
| [16](receipts/16.md) | Reversible BF16 field transforms | **7.01×** speedup | NumPy field transform |
| [17](receipts/17.md) | Retrieving calculation skills on MedCalc-Bench | **98.00%** Recall@10 | BM25 |
| [18](receipts/18.md) | Selecting four Catalan ordinals per batch | **2,412.05×** speedup | Independent rank-bisection |
| [19](receipts/19.md) | Selecting a browser by capability | **−84.79%** p95 latency | Current Gearbox |
| [20](receipts/20.md) | A million checked lookups across 200 million book keys | **2.23×** speedup | Full-array binary search |
| [21](receipts/21.md) | Skipping unnecessary attention in a byte model | **−61.05%** round-trip time | Eager |
| [22](receipts/22.md) | Retrieving complete tool sets on 160 tasks | **89.84%** mean recall | Import-aware ElasticRoot |
| [23](receipts/23.md) | A reversible language transform for Wikipedia | **−13.07%** package size | Zstd identity B |
| [24](receipts/24.md) | Selective filename queries over HTTP | **2.39×** speedup | Elasticsearch |
| [25](receipts/25.md) | Compiling 32 skill bundles | **−71.97%** build time | Original builder |
| [26](receipts/26.md) | Learning which skills to keep | **+33.51%** top-five hits | Frozen skill pool |
| [27](receipts/27.md) | Resolving 12,000 agent profiles | **−81.59%** parent lookup time | Original parent |
| [28](receipts/28.md) | Evolving a ranking policy | **88.72%** nDCG@5 | BM25 |
| [29](receipts/29.md) | Atlas Engel with shared work on CPU and GPU | **4.32×** speedup | Shared CPU version |
| [30](receipts/30.md) | Two trillion independent integer operations | **19.80×** speedup | Ryzen 7 SIMD |
| [31](receipts/31.md) | Processing 16.78 million Prism and Radix24 items | **8.21×** speedup | CPU lut joined, 8 CPU workers |
| [32](receipts/32.md) | Returning 131,072 Notebook cases to the host | **179.29×** speedup | Native CPU, one worker |
| [33](receipts/33.md) | Exact results after perturbing SIFT coordinates | **9.08×** speedup | Faiss FP32 FlatL2 |
| [34](receipts/34.md) | Lower energy for exact FP64 search | **−57.42%** energy per batch | Ryzen CPU |
| [35](receipts/35.md) | Finding where the CPU and GPU switch places | **1% → 10%** energy lead flips | CPU and GPU at three densities |
| [36](receipts/36.md) | Six CUDA histogram kernels | **−35.23%** histogram time | Shared counters and merge |
| [37](receipts/37.md) | Avoiding full decode in a retrieval proxy | **91.73×** speedup | Full decode |
| [38](receipts/38.md) | Removing overhead from a billion-byte archive | **−8.43%** package size | Plain |
| [39](receipts/39.md) | Faster decode for existing archives | **−8.27%** median decode time | Window, ten paired inputs |
| [40](receipts/40.md) | Scheduling large files first | **−11.76%** batch time | Parallel file queue |
| [41](receipts/41.md) | Ohio clock census through one million | **9.78×** speedup | CPU C/OpenMP 16 threads, median of 3 |
| [42](receipts/42.md) | Retrieving memory during concurrent writes | **−30.28%** p95 latency | Local scorer |
| [43](receipts/43.md) | A smaller memory footprint for vector search | **−82.17%** resident memory | Faiss CPU Flat |
| [44](receipts/44.md) | Every public AIME 2026 integer matched | **30/30** answers matched | Public answer key |
| [45](receipts/45.md) | A chromatic pilot carried over to WebAssembly | **253/256** completed | Chromatic teacher rule |
| [46](receipts/46.md) | Reducing browser tail latency and CPU energy | **−73.27%** p95 latency | Fixed Headless Shell |
| [47](receipts/47.md) | A browser executable under 100 KB | **−51.89%** shell size | Original |
| [48](receipts/48.md) | A sustained filename workload against SQLite | **5.29×** speedup | SQLite |
| [49](receipts/49.md) | Exact neighbours behind fresh 1% filters | **2.48×** speedup | NumPy |
| [50](receipts/50.md) | Six Git trees encoded and restored | **−27.90%** round-trip time | PB18 / two sections |

[Verification script](check.py) · [SHA-256 checksums](SHA256SUMS) · [More benchmark notes](../README.md)
