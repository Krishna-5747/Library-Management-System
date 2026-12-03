# Library Management System (COM5013 CW1)

A menu-driven Library Management System written in Python using object-oriented programming. It manages books and library users, lets users borrow and return books, and saves everything to a JSON file. Built for **COM5013 Algorithms and Data Structures** (Bucks New University, 2026-27).

## Features
Add / display / search (by ID, by partial title, by exact title) / update / delete books · register and list users · borrow and return books · list borrowed and available books · list books sorted by title · input validation and clear error messages · automatic saving to `data/library_data.json`.

## Data structures and algorithms
| Need | Choice | Cost |
|---|---|---|
| Find a book/user by ID | Dictionary (hash map) | O(1) average |
| Display / filter collections | Lists | O(n) |
| Partial title search (unsorted) | **Linear search** (hand-written) | O(n) |
| Sorted display | **Merge Sort** (hand-written, stable) | O(n log n) |
| Exact title search | Merge Sort + **Binary Search** (hand-written, first match) | O(n log n) + O(log n) |
| Comparison only | Bubble Sort (not used by the app) | O(n²) |

## Run it
Requires Python 3.9 or later; no extra packages.
```
python main.py
```
## Run the tests
```
python -m unittest discover -v        # run all tests
python run_tests_report.py            # run all tests and regenerate documentation/testing_report.md
python benchmark.py                   # optional timing experiment
```

## Project structure
```
main.py          menu / user interface (LibraryApp, read_int, read_text)
library.py       Library class: business rules
models.py        Book and User classes + validation
algorithms.py    linear_search, binary_search, merge_sort, bubble_sort
storage.py       save_library / load_library (JSON)
exceptions.py    custom exception classes
tests/           unittest test suites (59 tests)
data/            library_data.json (sample data)
documentation/   design, testing report, plan, demo guide, GitHub guide, wiki pages
report/          COM5013_CW1_Report.md
```
## Known limitations
No loan due dates or fines; exact-title search re-sorts on every query; whole JSON file is rewritten on every change; single user at a time; no authentication. See `documentation/wiki/Known-Limitations.md`.
