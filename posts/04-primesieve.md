# Primesieve 13.0 at 10¹³ with two EratMedium alignment cutoffs

Increasing the EratMedium alignment cutoff from ½ to ¾ of the sieve size reduced median sieve time by 7.32% in the interleaved series. The result varied with run order in two subsequent pairs. In each pair, the first build finished sooner and consumed more CPU-package energy.

| Comparison | Stock (½) | Modified (¾) | Change from stock |
|---|---:|---:|---:|
| Interleaved series, median (3 stock, 2 modified) | 222.285 s | 206.007 s | −7.32% |
| Stock first | 173.126 s | 185.099 s | +6.92% |
| Modified first | 209.868 s | 183.923 s | −12.36% |

The three interleaved stock runs ranged from 185.163 to 225.956 s. That 40.793 s spread exceeded the 16.278 s difference between medians. Only one of the nine runs in the series met the pre-run CPU load limit of 12.5%.

Linear interpolation between adjacent stock runs gave estimated reductions of 4.57% and 8.17% at the two modified runs’ midpoints. A separate EratSmall variant with a 24 KiB chunk limit increased median time by 6.42% relative to stock.

All four builds passed the upstream self-test. All 13 runs returned 346,065,536,839 primes. The table reports CLI sieve time on Windows 11, AMD Ryzen 7 8745HX, 16 threads, with automatic sieve sizing. CPU-package energy includes concurrent processes.

`primesieve 1e13 --quiet --time --count=1 --threads=16`

[Individual runs](04-primesieve-runs.csv) · [Summary measurements](../measurements.csv) · [Primesieve](https://github.com/kimwalisch/primesieve) · [OpenBenchmarking workload](https://openbenchmarking.org/test/pts/primesieve-1.14.1)
