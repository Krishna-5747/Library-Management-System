"""Small timing experiment supporting the report (not part of the app)."""

import random
import time

from algorithms import binary_search, bubble_sort, linear_search, merge_sort


def timed(function, *args):
    start = time.perf_counter()
    function(*args)
    return time.perf_counter() - start


def main():
    rng = random.Random(42)
    lines = ["# Benchmark results (measured on this machine)", "",
             "## Sorting random integers (seconds)", "",
             "| n | Bubble Sort | Merge Sort | Python built-in sorted() |",
             "|---|---|---|---|"]
    for n in (500, 1000, 2000, 4000):
        data = [rng.randint(0, 10 ** 6) for _ in range(n)]
        lines.append(f"| {n} | {timed(bubble_sort, data):.4f} | "
                     f"{timed(merge_sort, data):.4f} | {timed(sorted, data):.6f} |")
    big = [rng.randint(0, 10 ** 9) for _ in range(1_000_000)]
    lines += ["", f"Merge Sort on 1,000,000 integers: {timed(merge_sort, big):.2f} s "
              "(Bubble Sort would need about 5 x 10^11 comparisons and was not run).", "",
              "## Searching 1,000,000 sorted integers for a missing value (seconds)", ""]
    ordered = merge_sort(big)
    lines.append(f"- Linear search: {timed(linear_search, ordered, lambda x: x == -1):.4f} s")
    lines.append(f"- Binary search: {timed(binary_search, ordered, -1):.8f} s")
    text = "\n".join(lines) + "\n"
    print(text)
    with open("documentation/benchmark_results.md", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
