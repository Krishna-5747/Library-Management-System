# In-class Demonstration Guide (5-10 minutes)

Rule for yourself: **you must be able to explain every line you submit.** Read each file once, then close it and explain it out loud. Change a small thing (e.g. a message), run the tests, and see what happens - that is how you learn it.

## 1. Demonstration script (about 8 minutes)
| Time | Do | Say |
|---|---|---|
| 0:00 | Show folder in editor | "Each file has one job: models = data, library = rules, algorithms = search/sort, storage = save/load, main = menu." |
| 1:00 | `python main.py` | "Menu-driven; every change is saved." |
| 1:30 | Option 8 twice (register Alice id 1, Bob id 2) | "Users are stored in a dictionary keyed by ID." |
| 2:00 | Option 1 three times (IDs 101-103) | "Book IDs must be positive whole numbers." |
| 2:45 | Option 1 with ID 101 again; then type `abc` for a menu choice | "Duplicate IDs and bad input give a message, not a crash." |
| 3:30 | Option 10 (book 102, user 1), then again (user 2) | "Second borrow is blocked - book is on loan." |
| 4:15 | Option 11 on 103 | "Returning a book that was not borrowed is blocked." |
| 4:45 | Options 12, 13 | "Borrowed and available lists." |
| 5:15 | Option 4 `python`, then option 5 `clean code` | "Partial = linear search. Exact = merge sort then binary search; case-insensitive." |
| 6:15 | Option 14 | "Merge sort by title." |
| 6:45 | Option 0, restart, option 2 | "Data survived restart - JSON file." |
| 7:15 | Terminal: `python run_tests_report.py` | "59 tests: normal, boundary, failure, 100,000 books, 1,000,000 numbers, integers over 64 bits." |
| 8:00 | Show GitHub commits, issues, wiki | "Development history, planning and docs." |

## 2. How the application works (step by step)
1. `main()` calls `load_library()`, which reads the JSON file (or starts empty) and returns a `Library` plus any warnings.
2. `LibraryApp.run()` prints the menu, reads a number with `read_int` (re-asks on bad input) and calls the matching method from a dictionary of actions.
3. Each action reads input, then calls a `Library` method. `Library` validates (via `Book`/`User`), applies the rules and raises an exception if something is wrong.
4. `run()` catches `LibraryError`, prints the message and shows the menu again.
5. After any change (add, update, delete, register, borrow, return) `save_library()` writes the file.

## 3. Every class and function
* **exceptions.py** - six small classes. `LibraryError` is the parent so one `except LibraryError` catches them all.
* **models.py** - `validate_id/text/year` check values. `Book`: private attributes `_title...`; `@property` getters; setters validate; `mark_borrowed/mark_returned` change `_borrowed_by` and refuse illegal changes; `is_available`; `to_dict/from_dict` for JSON; `__str__` for printing. `User`: same idea, plus email check.
* **library.py** - `Library`: `add_book`, `add_existing_book` (used when loading), `get_book` (dict lookup), `find_books_by_title` (linear search), `find_books_by_exact_title` (merge sort + binary search + collect neighbours), `update_book` (validates everything first, so it is all-or-nothing), `delete_book` (refuses if borrowed), `register_user`, `get_user`, `get_users`, `borrow_book`, `return_book`, `get_all_books`, `get_books_sorted_by_title`, `get_available_books`, `get_borrowed_books`.
* **algorithms.py** - see section 5.
* **storage.py** - `save_library` writes to a `.tmp` file then `os.replace` (so a crash cannot corrupt the real file). `load_library` skips bad/duplicate records and returns warnings; invalid JSON raises `StorageError`.
* **main.py** - `read_text`, `read_int`, `print_books`, `LibraryApp` (menu and one method per menu option), `main`.

## 4. Data structures in simple language
* **Dictionary (hash map):** like a coat-check - hand over a ticket number (ID) and get your coat (Book) straight away without searching every hook. A hash function turns the key into a position. Two keys sometimes land in the same place (a *collision*); Python handles that for us. Fast on average, slow only if many keys collide.
* **List:** an ordered row. Good for showing things in order or visiting every item; slow to find one item without looking at each.

## 5. Algorithms in simple language
* **Linear search:** check items one by one. Works on messy data. Time grows in step with the number of items.
* **Binary search:** like guessing a number 1-100 with "higher/lower": look in the middle, throw away half each time. Only works if the list is sorted. 1,000,000 items need about 20 looks.
* **Merge sort:** split the pile in half until single cards remain, then merge sorted piles by repeatedly taking the smaller top card. About n x log n steps always. Stable: equal titles stay in original order.
* **Bubble sort:** compare neighbours and swap; repeat. Simple but about n x n steps. Not used in the app.

## 6. Big O in simple language
Big O describes how the work grows when the amount of data (n) grows, ignoring small details. O(1): same work however big n is. O(log n): doubling n adds one step. O(n): double the data, double the work. O(n log n): slightly more than O(n). O(n squared): double the data, four times the work. **Best/average/worst** = the luckiest, typical and unluckiest inputs for the same algorithm.

## 7. Likely lecturer questions and answers
**Design**
1. *Why a dictionary for books?* Almost every operation starts with an ID. Dictionary lookup is O(1) on average, and the duplicate-ID check is just `in`.
2. *What goes wrong with a dictionary?* Worst case O(n) if many keys collide; uses more memory than a list; has no title order.
3. *Why not a list of books?* Finding by ID would be O(n) each time.
4. *Separate chaining vs open addressing?* Chaining keeps a small list in each slot; open addressing probes for another free slot. I use Python's built-in `dict`, which handles collisions itself, so I did not write my own hash table. (Be honest: this is a limitation; a custom hash table would be a possible extension.)
5. *Why linear search for partial titles?* Substring matching cannot use binary search, and data isn't sorted by title.
6. *Why merge sort not bubble?* Merge sort is O(n log n) in all cases, bubble is O(n squared) in average/worst. Benchmark: 4,000 numbers - bubble 0.84 s, merge 0.013 s. For 200 records either is fine.
7. *Is merge sort always best?* No. It uses O(n) extra memory; for tiny or nearly sorted lists simpler sorts (or insertion sort) can be as good; Python's built-in sort is faster in practice but the assignment wants my own.
8. *Weakness in your design?* Exact-title search sorts the whole list every time (O(n log n)), which is slower than one linear scan. Fix: keep a cached sorted list and only re-sort after a change. I kept it to demonstrate merge sort + binary search together.
9. *Why does binary search return the first match?* Titles can be duplicated (several copies). Continuing left after a match finds the first, then I collect the neighbours.
10. *Why a stable sort?* Equal titles stay in the order they were added.
11. *Why a linked list isn't used?* No mid-collection insertion needed; no fast lookup by ID; can't binary search.
**Big O**
12. *Complexity of binary search?* O(log n). Best case for the classic version is O(1) (middle item matches); my leftmost version always keeps searching so it is O(log n) every time.
13. *Complexity of merge sort?* O(n log n) best, average, worst; O(n) space.
14. *Best/worst case of bubble sort?* O(n) already sorted (with early exit); O(n squared) reversed/average.
15. *Linear search complexity in your code?* O(n) always, because I collect all matches rather than stopping at the first.
**Testing and scalability**
16. *What edge cases did you test?* Empty library, empty/blank/None text, zero/negative/float/bool IDs, boundary years (999, 1000, future), duplicate IDs, borrowing/returning errors, corrupt and partly-invalid data files, IDs above 2**64, 100,000 books, 1,000,000 integers.
17. *Why can IDs exceed 64 bits?* Python ints have arbitrary precision - no overflow. (In C++/Java you would need a big-integer type.)
18. *How do you know tests can fail?* I temporarily broke the code (changed the merge tie-break, made binary search stop at first match, removed the borrow check) and tests failed as expected.
19. *Does it scale to a million books?* Dictionary operations yes; listing/search are O(n) and sorting O(n log n) (3.8 s for 1,000,000 numbers on my machine). JSON file rewrite is O(n) per change - for millions use a database.
20. *How did you use AI?* State honestly how you used it (e.g. "to help draft and review code which I then read, tested and can explain") - the brief says AI use is accepted but you must be able to explain it.
