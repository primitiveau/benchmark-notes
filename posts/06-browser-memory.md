# 337 MiB for Primitive Air in WebXPRT

Primitive Air used **337 MiB of private working set** in a WebXPRT 5 run on our Windows workstation. Chrome used **1,145 MiB**. The reported scores were **96** and **99**, respectively.

The amount saved depended on the workload. In Speedometer 3.1, Air used **521 MiB** and scored **32.95**, while ungoogled Chromium used **772 MiB** and scored **33.15**. In MotionMark at 60 fps, Air used **572 MiB** to Edge’s **606 MiB** and scored **16.6% lower**.

We measured the process tree’s private resident RAM just after each vendor score. Speedometer uses medians from two alternating launches per browser. WebXPRT and MotionMark each had one completed Air run. The graphics result gives us a clear place to look next.

[WebXPRT 5](https://www.principledtechnologies.com/wx5/) · [Speedometer 3.1](https://browserbench.org/Speedometer3.1/) · [MotionMark 1.3.2](https://browserbench.org/MotionMark1.3.2/) · [Published measurements](../measurements.csv)
