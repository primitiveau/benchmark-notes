# Grayscale on an RTX PRO 6000

On a 2,048 × 2,048 GPU MODE grayscale fixture, our fused CUDA path brought device time from **106.91 µs to 22.43 µs** in one matched pass. Every route produced a materialized output that passed the same checker.

The full host request went from **2.367 ms to 2.284 ms** in that pass. That’s a **79% device-time reduction** and a **3.5% reduction** at the host boundary. It’s a good reminder to time the thing the caller waits for.

The simple fused scalar kernel took **21.92 µs** at the device boundary. That gives us a tighter next comparison than the upstream template when we try another vectorized variant.

Each route had 21 interleaved samples in this pass on an RTX PRO 6000. These are local measurements on the public practice fixture.

[GPU MODE reference kernels](https://github.com/gpu-mode/reference-kernels) · [Published measurements](../measurements.csv)
