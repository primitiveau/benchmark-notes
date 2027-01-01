# Primitive Air memory use and browser benchmark scores

Primitive Air used less private resident memory and recorded lower scores in all three comparisons. The largest memory difference was 808 MiB in WebXPRT 5. The largest relative score difference was 16.6% in MotionMark.

| Benchmark | Comparison browser | Air memory | Comparison memory | Air score | Comparison score |
|---|---|---:|---:|---:|---:|
| WebXPRT 5 | Chrome | 337 MiB | 1,145 MiB | 96 | 99 |
| Speedometer 3.1 | Ungoogled Chromium | 521 MiB | 772 MiB | 32.95 | 33.15 |
| MotionMark 1.3.2, 60 fps | Edge | 572 MiB | 606 MiB | 4,231.51 | 5,070.76 |

Memory is the private working set of the browser process tree immediately after each benchmark reported its score. Speedometer values are medians from two alternating launches per browser. WebXPRT and MotionMark each had one completed Air run. Tests ran on Windows 11 with a Ryzen 7 8745HX and an RTX 5060.

[WebXPRT 5](https://www.principledtechnologies.com/wx5/) · [Speedometer 3.1](https://browserbench.org/Speedometer3.1/) · [MotionMark 1.3.2](https://browserbench.org/MotionMark1.3.2/) · [Published measurements](../measurements.csv)
