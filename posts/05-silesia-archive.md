# File scheduling for Zstandard compression on Silesia

With four workers, scheduling the largest files first reduced median archive and restore time from 0.433 to 0.382 s (11.76%). The sequential baseline took 0.884 s. All three configurations produced 66,138,522-byte archives and restored all 12 files byte for byte.

Median CPU-package energy was 46.01 J for sequential processing and 23.11 J for the largest-first schedule. The meter included concurrent CPU activity on the shared Ryzen 7 8745HX.

The experiment used Zstandard level 3 and three rounds with randomized execution order. Timing began with the inputs in memory and included compression, archive serialization, decompression and verification.

[Silesia corpus](https://sun.aei.polsl.pl/~sdeor/index.php?page=silesia) · [Zstandard](https://github.com/facebook/zstd) · [Published measurements](../measurements.csv)
