# Tiled convolution on the GPU MODE practice board

On [conv2d_v3](https://www.gpumode.com/leaderboard/777?tab=rankings), the public A100 score fell from 2,556.231 ms with deterministic cuDNN to 3.942 ms with a tiled Fourier transform. The H100 score fell from 75.263 to 22.647 ms and the B200 score from 60.557 to 19.883 ms.

| GPU | 18 Dec control | 1 Jan selected | Public rank on 1 Jan | Fastest entry on 1 Jan |
|---|---:|---:|---:|---:|
| A100 | 2,556.231 ms | 3.942 ms | 12 of 19 | 0.780 ms |
| H100 | 75.263 ms | 22.647 ms | 10 of 16 | 2.811 ms |
| B200 | 60.557 ms | 19.883 ms | 16 of 21 | 0.202 ms |

The board lists five benchmark configurations. The largest, identified in the practice timing output, uses one 256 × 256 image, 128 input and output channels and 32 × 32 filters. Unit stride and no padding produce 6,480,000 FP32 values. GPU MODE checks the output against its reference with absolute and relative tolerances of 0.001.

The tiled implementation transforms overlapping 64 × 64 patches and reuses each transformed filter. A complex matrix product sums the channel contributions. Each inverse transform supplies a 33 × 33 region free of wraparound. The H100 and B200 versions recompute cancellation-sensitive outputs in a fixed FP32 order. The A100 version uses the spectral result directly. An earlier direct A100 implementation failed the full-size comparison and received no score.

Each experimental time is the public geometric mean reported by GPU MODE for one ranked submission. The controls ran on 18 December 2026 and the selected entries on 1 January 2027. The table shows the lowest public time among four valid January implementations per GPU. All three selected entries passed public and held-out checks.

The A100 comparison reflects an unusually slow December control. The runs used different sessions on hosted hardware. GPU clocks, power limits and the software environment were uncontrolled. The board measures device execution with the inputs already on the GPU. Compilation and queue time are excluded. Energy was unavailable.

[Public scores and submission IDs for all 16 ranked attempts](09-gpu-mode-convolution.csv)
