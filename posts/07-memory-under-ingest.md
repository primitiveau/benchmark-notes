# Primitive Memory retrieval under concurrent writes

For 96 readable records, local scoring had a p95 latency of 4.52 ms and Qdrant exact REST had a p95 latency of 12.50 ms. Both returned the expected top ten for all 96 queries.

| Backend | p95 latency | Gross energy per query | Concurrent writes per second |
|---|---:|---:|---:|
| Local scorer | 4.52 ms | 0.289 J | 31.9 |
| Qdrant exact REST | 12.50 ms | 0.526 J | 32.1 |

The test used the Primitive Memory retrieval API with synthetic records stored on disk. A second tenant wrote to SQLite during the queries. Timings include permission checks, projection synchronization and result assembly. Receipt logging was disabled for both backends. Exhaustive dot-product search supplied the reference results. Energy includes gross CPU-package and GPU-board consumption during reads and writes on a Ryzen 7 8745HX and RTX 5060.

The integration passed checks for tenant isolation, permission revocation before delivery and replay of deletions after a process restart. Local scoring remains the default. Qdrant is available through the backend feature flag.

[Qdrant exact query API](https://api.qdrant.tech/api-reference/search/query-points) · [Published measurements](../measurements.csv)
