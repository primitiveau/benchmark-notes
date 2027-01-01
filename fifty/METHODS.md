# Reading and verifying the results

[All 50 findings](README.md) · [Numeric export](results.json) · [CSV](measurements.csv)

Primitive selected these findings from previously recorded experiments. We prioritised named controls, interpretable outputs and substantial changes. Selection favours interesting effects and includes counterexamples. No new timing runs were made for this collection. Repeated workloads and related experiments mean there are fewer than 50 independent studies.

### What the receipts contain

- Each receipt has a stable two-digit number. Comparison IDs such as M001 identify measured pairs within this edition. Receipts 19 and 46 share the same mixed-queue control. That accounts for 146 rows and 145 distinct comparison IDs.
- Dates are the dates recorded in the research ledger. Baseline and candidate labels identify the two runs. In a control row the candidate can be a competing implementation. The CSV field `better` gives the preferred direction of the measured quantity.
- Tables round figures for reading. The CSV and JSON retain the exported values. A score marked as a ratio is a fraction, so 0.95 means 95%. The reference row for an absolute result provides context. A perfect count can be a tie.
- Speedup equals reference time divided by candidate time. A reduction is the fraction of the reference value saved. A result such as −58.40% means 58.40% less time. Receipt 39 uses a median of ratios. Receipt 26 pools two seeds. Receipts 34 and 35 compare paired batch energy readings.
- Each energy figure covers the specified CPU package, GPU board or the two together. A board may draw power during CPU work. These are gross component measurements. Wall power, cooling and unmeasured components are unknown.
- Timings in different receipts can have different input sizes, hardware, transfer boundaries, worker counts, quality requirements and warmup policies. Avoid ranking across those boundaries. Some tests were on shared hardware. Receipt 04 identifies a discrepancy between the guest and host timers.

### Check the arithmetic

From this directory with Python 3.9 or later, run

```sh
python check.py
```

The standard-library check validates checksums, recomputes 50 headline numbers, matches the CSV against JSON and checks repeated comparison IDs. For receipt 39 it checks the ten decoded time pairs against the summed totals. SHA-256 detects changes against the published manifest. The repository commit identifies the release.

This is a publication of measurement summaries. Original workloads, private implementations, raw machine logs, user data and private paths stay outside this release. The script checks internal consistency. Independent performance reproduction requires a separate run with the same data, hardware conditions and output requirements.
