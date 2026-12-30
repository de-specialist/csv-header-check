# CSV Header Check

Catch upstream column changes before loading a CSV into a warehouse.
Requires Python 3.10+ and uses only the standard library.

Create a reference file containing just the expected header, then compare a delivery.

    printf 'id,total\n' > expected.csv
    printf 'id,amount\n1,42\n' > delivery.csv
    python3 header_check.py expected.csv delivery.csv

This example reports missing total and added amount and exits with code 1.
Use the exit status to stop a pipeline before ingestion.

| Code | Meaning |
| --- | --- |
| 0 | Exact match including case, whitespace and order |
| 1 | Added, removed or reordered columns |
| 2 | Invalid input, duplicate or blank names, or file error |

Supports comma-separated UTF-8 with optional BOM and quoted names.
Only the header is checked. Row widths and data types are outside scope.
Diagnostics can include column names. Use synthetic examples in public issues.

Run tests with `python3 -m unittest -v`. Contributions welcome with a regression test.
Licensed under ISC.
