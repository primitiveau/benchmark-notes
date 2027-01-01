# GPU MODE grayscale conversion on the RTX PRO 6000

On a 2,048 × 2,048 RGB image, the fused vector kernel reduced median device time by 79.0% relative to the upstream implementation. Including input and output transfers, the reduction was 3.5%. The fused scalar kernel recorded the lowest median device time.

| Implementation | Median device time | Median end-to-end time |
|---|---:|---:|
| GPU MODE submission template | 106.91 µs | 2.367 ms |
| PyTorch with a preallocated output | 77.02 µs | 2.328 ms |
| Primitive fused scalar | 21.92 µs | 2.285 ms |
| Primitive fused vector, four pixels per group | 22.43 µs | 2.284 ms |

Each implementation produced a complete image and passed the GPU MODE checker. This local test used 21 interleaved samples per implementation in one pass. CUDA events measured device time. The end-to-end timer included the host upload, kernel execution, result transfer and synchronization.

[GPU MODE reference kernels](https://github.com/gpu-mode/reference-kernels) · [Published measurements](../measurements.csv)
