# 7.3% less time on a full Primesieve run

We changed the alignment cutoff in the medium-prime stage of Primesieve 13.0 and reran the full native Windows CLI count through **10¹³**. The median went from **222.285 s to 206.007 s** on a Ryzen 7 8745HX. Both builds counted **346,065,536,839 primes** and passed the upstream self-test.

There were three stock runs and two tuned runs. The two local paired improvements were **4.57% and 8.17%**, with the candidate order reversed in the second block. A separate smaller-chunk experiment was **6.42% slower** than the stock median.

We’ll keep those repetitions and the loss beside the headline. The shared workstation had enough background load that a single good run would have been a poor basis for a claim.

[Primesieve](https://github.com/kimwalisch/primesieve) · [Public workload profile](https://openbenchmarking.org/test/pts/primesieve-1.14.1) · [Published measurements](../measurements.csv)
