# 50 benchmarks from Primitive

10 December 2026 to 1 January 2027

We’ve been seeing how much work we can get out of an RTX 5060 and a Ryzen 7. Most of the GPU runs here are on that 5060. We also got some time on an RTX PRO 6000 for [one of the bigger batches](receipts/32.md).

Click a test for the numbers on both sides of the comparison.

[CSV](measurements.csv) · [JSON](results.json) · [Methods](METHODS.md)

[Search](#search) · [Compression](#compression) · [AI and developer tools](#ai-and-developer-tools) · [CPU and GPU](#cpu-and-gpu) · [Browsers](#browsers) · [Maths and simulation](#maths-and-simulation)

## Search

| Test | Result |
|---|---|
| [01 · Exact top-ten search on SIFT1M, RTX 5060](receipts/01.md) | 465.17 ms → 24.84 ms |
| [02 · Foundry filename search across 5.48 million files](receipts/02.md) | 56.23 ms → 4.19 ms |
| [08 · DEEP vector search with a second pass in FP64](receipts/08.md) | 448.30 ms → 54.62 ms |
| [20 · A million lookups in 200 million book keys](receipts/20.md) | 262 ns per lookup |
| [24 · 104 filename searches over HTTP](receipts/24.md) | 26.63 ms → 11.13 ms |
| [33 · What happens if we move the SIFT points a fraction?](receipts/33.md) | 54.85 ms for 10,000 queries |
| [37 · Reading the index instead of decoding the lot](receipts/37.md) | 627.02 ms → 6.84 ms |
| [42 · Searching memory while another tenant writes](receipts/42.md) | 61.72 ms → 43.03 ms at p95 |
| [43 · Resident memory for filtered vector search](receipts/43.md) | 323.89 MiB → 57.77 MiB |
| [48 · FileMatch and SQLite across 173,771 matches](receipts/48.md) | 13.44 ms → 2.54 ms |
| [49 · Finding neighbours when only 1% qualify](receipts/49.md) | 64 queries in 0.976 ms |

## Compression

| Test | Result |
|---|---|
| [07 · Packing a billion bytes of Wikipedia, decoder included](receipts/07.md) | 135,407,770 bytes |
| [04 · Decoding enwik9 with four workers](receipts/04.md) | 241.38 s → 100.42 s |
| [39 · A quicker decoder for the archives we already have](receipts/39.md) | 8.27% less time, median of ten pairs |
| [13 · Reading 24 parts of a compressed archive](receipts/13.md) | 23.59 ms → 0.57 ms |
| [40 · Packing the big files first](receipts/40.md) | 433 ms → 382 ms |
| [23 · What are the spaces in Wikipedia worth?](receipts/23.md) | 31.43 MB → 27.32 MB |
| [21 · Skipping attention calls on 1 MiB of text](receipts/21.md) | 1.578 s → 0.615 s |
| [15 · Peak memory while decoding enwik9](receipts/15.md) | 1,226 MiB → 5.29 MiB |
| [38 · C38 archive size including decoder](receipts/38.md) | 306.58 MB → 280.74 MB |
| [50 · Packing and restoring six Git directory trees](receipts/50.md) | 27.79 s → 20.04 s |

## AI and developer tools

| Test | Result |
|---|---|
| [03 · Picking coding skills from a catalogue of 26,262](receipts/03.md) | 1,000 complete sets from 1,140 tasks |
| [06 · Which five conversations would you pull up?](receipts/06.md) | 440 of 470 questions |
| [12 · Searching documents before sending them to a 2B model](receipts/12.md) | 10.66 million → 736,998 tokens |
| [17 · Finding calculation skills for 1,100 questions](receipts/17.md) | 98% Recall@10 |
| [22 · Picking the tools for 160 coding jobs](receipts/22.md) | 71 → 122 complete sets |
| [25 · Compiling 32 skill bundles](receipts/25.md) | 18.45 s → 5.17 s |
| [26 · Which 40 skills would you swap out?](receipts/26.md) | 191 → 255 top-five hits |
| [27 · Looking up 12,000 agent profiles](receipts/27.md) | 1.195 s → 0.220 s |
| [28 · Five generations of skill rankings](receipts/28.md) | 86.04% → 88.72% nDCG@5 |
| [05 · Finding names and other sensitive text in 100,000 synthetic records](receipts/05.md) | 42.81% → 82.50% F1 |

## CPU and GPU

| Test | Result |
|---|---|
| [29 · Atlas Engel on the CPU and RTX 5060](receipts/29.md) | 20.25 ms → 4.69 ms |
| [30 · Mix64 on two trillion distinct inputs](receipts/30.md) | 227.34 s → 11.48 s |
| [31 · 16,777,216 items in a single GPU call](receipts/31.md) | 22.89 ms → 2.79 ms |
| [32 · POP! POP! on an RTX PRO 6000, including transfers](receipts/32.md) | 35.79 ms → 0.200 ms |
| [34 · Energy per batch for double-precision search](receipts/34.md) | 93.12 → 39.65 mJ |
| [35 · Lower energy per batch by share of eligible rows](receipts/35.md) | CPU at 1%, GPU at 10% and 50% |
| [36 · Six CUDA histograms](receipts/36.md) | 12.49 μs → 8.09 μs |
| [16 · Splitting and rejoining BF16 values](receipts/16.md) | 325.59 ms → 46.44 ms |

## Browsers

| Test | Result |
|---|---|
| [14 · Skipping repeated browser layouts](receipts/14.md) | 968 ms → 110 ms |
| [19 · Picking a browser to suit the request](receipts/19.md) | 3.08 s → 468 ms at p95 |
| [46 · A browser test with 288 requests](receipts/46.md) | 165.52 ms → 44.24 ms at p95 |
| [47 · Air browser shell with a shared runtime](receipts/47.md) | 203,264 → 97,792 bytes |

## Maths and simulation

| Test | Result |
|---|---|
| [10 · A flight controller with 49 parameters](receipts/10.md) | 256 of 256 courses |
| [45 · Teaching the pilot to use colour](receipts/45.md) | 253 of 256 courses |
| [09 · Solving and checking the cubes 91 SAT instance](receipts/09.md) | 1.92 s → 1.12 s |
| [11 · Finding 219,887 twin prime pairs](receipts/11.md) | 984 windows in 7.16 ms |
| [18 · Selecting four large ranks in the Catalan test](receipts/18.md) | 107 ms → 44.4 μs |
| [41 · Ohio clock census to one million](receipts/41.md) | 79.84 s → 8.16 s |
| [44 · Checking the 30 public AIME 2026 answers](receipts/44.md) | 30 of 30 with Python |

[All benchmark notes](../README.md) · [Check the numbers](check.py) · [File checksums](SHA256SUMS)
