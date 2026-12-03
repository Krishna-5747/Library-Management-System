# System Design

## Requirements
**Functional:** FR1 add book · FR2 display books · FR3 search by ID · FR4 search by title · FR5 update book · FR6 delete book · FR7 register user · FR8 display users · FR9 borrow · FR10 return · FR11 display borrowed · FR12 display available · FR13 handle invalid input · FR14 block borrowing unavailable books · FR15 block returning un-borrowed books · FR16 handle duplicate IDs and invalid records · FR17 menu interface · FR18 save/load.
**Non-functional:** simple readable code; O(1) average ID lookup; works with 100,000+ books; no crash on bad input or a damaged data file.

## Architecture (layers)
```
main.py (LibraryApp: input/output only)
   |  calls
library.py (Library: rules)  --uses-->  algorithms.py (search/sort)
   |  uses                                   
models.py (Book, User, validation)       storage.py (JSON save/load) --uses--> library.py, models.py
exceptions.py (shared by all)
```
Separation: `main.py` never contains business rules; `library.py` never prints or reads input, so it can be unit-tested directly.

## Classes
| Class | Responsibility |
|---|---|
| `Book` | One book. Private attributes (`_title` etc.), properties with validation, `mark_borrowed`, `mark_returned`, `to_dict`/`from_dict`. ID is read-only. |
| `User` | One member; validates name and email. |
| `Library` | Holds two dicts (`_books`, `_users`); add/get/update/delete books; register users; borrow/return; list/sort/search. |
| `LibraryApp` | Menu loop, prompts, error display, auto-save. |
| Exceptions | `LibraryError` (base), `InvalidRecordError`, `DuplicateIdError`, `NotFoundError`, `BorrowError`, `StorageError`. |

## Data structures
* **`dict` book_id -> Book** (and user_id -> User): O(1) average get/insert/delete, so borrow/return/duplicate check are fast. Python 3.7+ dicts also keep insertion order, so "display all" is stable.
* **`list`**: created from `dict.values()` whenever we display, filter, search by title or sort.

## Algorithms (all hand-written in `algorithms.py`)
* **Linear search** - loop through every item, keep those where `is_match` is true. O(n). Used for partial title search.
* **Merge sort** - split list in half, sort halves recursively, merge by repeatedly taking the smaller front item (left item wins ties, so it is stable). O(n log n) always, O(n) extra memory.
* **Binary search (leftmost)** - keep `low` and `high`; look at the middle; go left if target is smaller or equal (remembering matches), right if larger. O(log n). Needs sorted input.
* **Bubble sort** - repeatedly swap neighbours that are out of order; stops early if a pass makes no swaps. O(n²); comparison only.

## Data file format (JSON)
`{"users": [{"user_id","name","email"}], "books": [{"book_id","title","author","year","borrowed_by"}]}` - `borrowed_by` is `null` when the book is on the shelf.

## Error handling approach
Validation happens in `models.py`; rule violations raise a `LibraryError` subclass; `LibraryApp.run` catches `LibraryError`, prints the message, and returns to the menu. Loading skips bad records with a warning rather than crashing.
