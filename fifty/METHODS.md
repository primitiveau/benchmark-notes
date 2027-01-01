# How we measured it

[All 50](README.md) · [CSV](measurements.csv) · [JSON](results.json)

Each page covers one experiment or a question we asked about a larger run. The tables use the timings and scores we recorded at the time. The full figures are in the CSV and JSON.

## Reading the tables

A speedup of 2× means the same job took half the time. For instance, the SIFT1M batch took 465.1658 ms with Faiss and 24.8392 ms with Primitive. Dividing the first time by the second gives 18.73×. In the [decoder test](receipts/39.md) we calculated the saving separately for each file and took the median.

Recall@10 tells us how much of the required set appeared in the first ten results. If a task calls for four skills and we find three of them, that’s 75% recall. A complete set means we found all four. nDCG@5 also takes their order into account.

Energy figures cover the CPU package, the GPU board or both, as marked. A GPU can draw power while the CPU does the work. We counted that draw when measuring both components. We didn’t meter the wall socket.

The test pages describe the hardware, warmup and timing boundaries where recorded. Some timings include copying data to the GPU and bringing the results back. Others time work on data already in device memory.

## Working with the CSV

Use the two-digit ID to find a test. Each measured pair also has a record number. There are 146 rows and 145 distinct pairs because [19](receipts/19.md) and [46](receipts/46.md) use the same mixed browser queue as a reference. The `better` column tells you whether a higher or lower value is preferable.

## Checking the arithmetic

Run this from the `fifty` directory with Python 3.9 or later.

```sh
python check.py
```

The script checks the file hashes, compares the CSV and JSON, and recalculates all 50 figures. It works offline using the Python standard library. The original software, inputs and machine logs stay private, so this checks the published data without rerunning the experiments.
