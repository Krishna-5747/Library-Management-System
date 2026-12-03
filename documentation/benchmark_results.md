# Benchmark results (measured on this machine)

## Sorting random integers (seconds)

| n | Bubble Sort | Merge Sort | Python built-in sorted() |
|---|---|---|---|
| 500 | 0.0115 | 0.0007 | 0.000051 |
| 1000 | 0.0484 | 0.0017 | 0.000119 |
| 2000 | 0.2175 | 0.0045 | 0.000229 |
| 4000 | 0.8431 | 0.0128 | 0.000651 |

Merge Sort on 1,000,000 integers: 3.76 s (Bubble Sort would need about 5 x 10^11 comparisons and was not run).

## Searching 1,000,000 sorted integers for a missing value (seconds)

- Linear search: 0.0553 s
- Binary search: 0.00002032 s
