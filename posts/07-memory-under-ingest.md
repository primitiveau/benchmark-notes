# Why Qdrant stayed opt-in

We wired Qdrant exact REST into Primitive Memory and tested it through the real retrieval path. The on-disk fixture passed tenant isolation, permission revocation before delivery, and tombstone replay after process kills.

Then we timed both backends under roughly **32 canonical writes per second** from a second tenant. With the same 96 authorized memories and exact top-10 answers, the local scorer came in at **4.52 ms p95 and 0.289 J/query**. Qdrant came in at **12.50 ms p95 and 0.526 J/query**.

We kept the local scorer as the default and left the Qdrant feature flag available. The next measurement we want is full retrieval at larger authorized sets, with projection work moved off the request path.

This was a synthetic, on-disk fixture on a Ryzen 7 8745HX and RTX 5060. Energy covers gross CPU package and GPU board draw during the measured reads and writes.

[Qdrant exact query API](https://api.qdrant.tech/api-reference/search/query-points) · [Published measurements](../measurements.csv)
