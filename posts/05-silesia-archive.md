# The order we pack files matters

We took the same 12 Silesia files and the same Zstd 3 setting, then gave the largest files to the parallel workers first. The full archive-and-restore time went from **0.884 s to 0.382 s**, with both archives measuring **66,138,522 bytes**. Every restored file was checked byte for byte.

The parallel queue before largest-first scheduling took **0.433 s**. That explains where the gain came from. Running files in parallel made the biggest difference, and scheduling the long files early shaved another **11.8%** off the parallel median.

The same full round trip used **46.01 J versus 23.11 J** of gross CPU-package energy on our shared Ryzen 7 8745HX workstation. This was one corpus and three shuffled rounds, timed from resident input through archive serialization and verified restore.

[Silesia corpus](https://sun.aei.polsl.pl/~sdeor/index.php?page=silesia) · [Zstandard](https://github.com/facebook/zstd) · [Published measurements](../measurements.csv)
