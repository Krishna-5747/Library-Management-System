# Testing Report - Library Management System

Generated automatically by `run_tests_report.py` on 2026-12-03 12:11 (Python 3.12.3, Linux).

**Result: 59 of 59 tests passed in 5.4 seconds.**

| Test ID | Test description | Input | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| A01 | Linear search: found, several matches, not found | [5, 3, 5, 9] looking for 5, then 7 | [5, 5] then [] | '[5, 5] and []' | PASS |
| A02 | Linear search on an empty list | [] looking for 1 | [] | [] | PASS |
| A03 | Linear search on a list of only zeros | [0, 0, 0] looking for 0 | [0, 0, 0] | [0, 0, 0] | PASS |
| A04 | Binary search finds first, middle and last items | [1, 3, 5, 7, 9] looking for 1, 5, 9 | Indexes 0, 2, 4 | [0, 2, 4] | PASS |
| A05 | Binary search for missing values (below, between, above) | [1, 3, 5, 7, 9] looking for 0, 4, 10 | -1 each time | [-1, -1, -1] | PASS |
| A06 | Binary search on empty and single-item lists | [] for 1; [4] for 4; [4] for 5 | -1, 0, -1 | [-1, 0, -1] | PASS |
| A07 | Binary search returns the FIRST duplicate | [1, 2, 2, 2, 2, 3] looking for 2 | Index 1 | 1 | PASS |
| A08 | Binary search using a key function | [('a', 1), ('b', 2), ('c', 3)] key=item[1], target 3 | Index 2 | 2 | PASS |
| A09 | Binary search with integers larger than 64 bits | [BIG-1, BIG, BIG+1] looking for 2**70 | Index 1 | 1 | PASS |
| A10 | Merge sort on empty and single-item lists | [] and [7] | [] and [7] | '[] and [7]' | PASS |
| A11 | Merge sort: unsorted, already sorted, reversed | [5, 2, 9, 1], [1, 2, 3], [3, 2, 1] | [1, 2, 5, 9], [1, 2, 3], [1, 2, 3] | ([1, 2, 5, 9], [1, 2, 3], [1, 2, 3]) | PASS |
| A12 | Merge sort with duplicates, negatives and all-zero lists | [3, -1, 3, 0, -1] and [0, 0, 0, 0] | [-1, -1, 0, 3, 3] and [0, 0, 0, 0] | 'correct' | PASS |
| A13 | Merge sort is stable | [('b',1), ('a',1), ('c',0)] sorted by number | [('c',0), ('b',1), ('a',1)] | [('c', 0), ('b', 1), ('a', 1)] | PASS |
| A14 | Merge sort leaves the original list unchanged | data = [3, 1, 2] | data still [3, 1, 2]; result [1, 2, 3] | ([3, 1, 2], [1, 2, 3]) | PASS |
| A15 | Merge sort with integers larger than 64 bits | [2**70, -2**70, 2**64, 0, 2**100] | [-2**70, 0, 2**64, 2**70, 2**100] | [-1180591620717411303424, 0, 18446744073709551616, 1180591620717411303424, 1267650600228229401496703205376] | PASS |
| A16 | Merge sort agrees with Python's sorted() on random data | 1,000 random ints, 5 different seeds | Identical results | '5/5 seeds identical' | PASS |
| A17 | Merge sort and binary search on 1,000,000 values | 1,000,000 random ints (seed 1); search 3 present values and 1 absent | Sorted ascending; each search correct | '1,000,000 sorted; searches correct' | PASS |
| A18 | Merge sort on 100,000 integers larger than 64 bits | 100,000 random ints between 2**64 and 2**128 | Sorted ascending | '100,000 big ints sorted' | PASS |
| A19 | Bubble sort (comparison only): normal, empty, sorted, duplicates | [4, 2, 9, 2], [], [1, 2, 3] | [2, 2, 4, 9], [], [1, 2, 3] | ([2, 2, 4, 9], [], [1, 2, 3]) | PASS |
| L01 | Add a valid book | add_book(1, 'Python Basics', 'A. Smith', 2015) | Book stored; 1 book in library | (1, 'Python Basics') | PASS |
| L02 | Add a duplicate book ID | add_book(1, ...) twice | DuplicateIdError; still 1 book | 'DuplicateIdError raised; original kept' | PASS |
| L03 | Search for an existing book by ID | get_book(2) | Returns 'Data Structures' | 'Data Structures' | PASS |
| L04 | Search for a nonexistent book ID | get_book(999) | NotFoundError | 'NotFoundError raised' | PASS |
| L05 | Borrow an available book | borrow_book(1, user 10) | Book not available; borrowed_by = 10 | (False, 10) | PASS |
| L06 | Borrow an already borrowed book | borrow_book(1, 10) twice | BorrowError on 2nd call | 'BorrowError raised; borrower still 10' | PASS |
| L07 | Return a borrowed book | borrow_book(1, 10) then return_book(1) | Book available again | True | PASS |
| L08 | Return a book that was never borrowed | return_book(1) | BorrowError | 'BorrowError raised' | PASS |
| L09 | Delete a book | delete_book(1) | Book removed; 2 left; ID 1 not found | 2 | PASS |
| L10 | Delete a borrowed book | borrow_book(1, 10) then delete_book(1) | BorrowError; book kept | 'BorrowError raised; 3 books remain' | PASS |
| L11 | Operations on an empty library | Library() with no data | Empty lists; searches find nothing; no crash | 'All results empty' | PASS |
| L12 | Empty, blank, None and non-text title/author | add_book(1, '', ...), '   ', None, 123 | InvalidRecordError each time; nothing stored | '8 invalid values rejected' | PASS |
| L13 | Zero, negative, text, float, bool and None IDs | add_book(0), (-5), ('7'), (1.5), (True), (None) | InvalidRecordError each time | '6 invalid IDs rejected' | PASS |
| L14 | Invalid years (boundaries) | year = 999, 0, -1, 9999, 'abc', None, 1000 | First six rejected; 1000 accepted | '6 rejected, boundary year 1000 accepted' | PASS |
| L15 | IDs larger than 64 bits | add 2**64+5 and 2**200, search, borrow, return | All operations work | (18446744073709551621, 1606938044258990275541962092341162602522202993782792835301376) | PASS |
| L16 | Update book details | update_book(1, title='New', year=2020) | Title and year changed; author unchanged | ('New', 'A. Smith', 2020) | PASS |
| L17 | Update a nonexistent book | update_book(999, title='X') | NotFoundError | 'NotFoundError raised' | PASS |
| L18 | Update with one valid and one invalid value | update_book(1, title='Valid', year=3000) | InvalidRecordError; title NOT changed | "Rejected; title still 'Python Basics'" | PASS |
| L19 | Update with no new values | update_book(1) | InvalidRecordError | 'InvalidRecordError raised' | PASS |
| L20 | Register users: valid, duplicate, bad email | register 11 valid; 10 again; 'no-at-sign' | Valid stored; duplicate and bad email rejected | '2 users stored' | PASS |
| L21 | Borrow with unknown book ID or unknown user ID | borrow_book(999, 10); borrow_book(1, 999) | NotFoundError both times; book stays available | 'NotFoundError x2; book 1 available' | PASS |
| L22 | Partial title search (linear search) | 'ALGO' (mixed case), 'zzz' | 1 match for 'ALGO'; 0 for 'zzz' | [3] | PASS |
| L23 | Exact title search (merge sort + binary search) with duplicate titles | 3 copies of 'Dune' among 6 books; search 'dune', 'Missing' | IDs [2, 4, 6] for 'dune'; [] for 'Missing' | [2, 4, 6] | PASS |
| L24 | Available and borrowed lists stay consistent | borrow book 1, then list both | Borrowed [1]; available [2, 3]; after return borrowed [] | 'lists consistent' | PASS |
| L25 | Books displayed sorted by title | Titles: Python Basics, Data Structures, Algorithms Unlocked | Order: Algorithms, Data, Python | ['Algorithms Unlocked', 'Data Structures', 'Python Basics'] | PASS |
| L26 | Large library of 100,000 books | add 100,000 books; lookup ID 99,999; borrow; sort by title | Counts correct; lookup, borrow and sorted order correct | '100000 books handled' | PASS |
| M01 | read_int re-asks after invalid input | answers: 'abc', '', '1.5', '-3', '5' with minimum 1 | Returns 5 after 4 error messages | 5 | PASS |
| M02 | read_int accepts a number larger than 64 bits | answer: 2**70 as text | Returns 2**70 | 1180591620717411303424 | PASS |
| M03 | read_text re-asks after blank input | answers: '', '   ', 'Hello' | Returns 'Hello' | 'Hello' | PASS |
| M04 | Full menu session: add, duplicate add, bad option, borrow, double borrow, return, bad return, exit | scripted answers | Errors shown, no crash, data saved and reloadable | '3 library errors shown; saved 1 book + 1 user' | PASS |
| M05 | Input stream closes unexpectedly (EOF) | add a user then EOF | Program saves and exits without crashing | 'saved and exited' | PASS |
| S01 | Save then load keeps all data, including loans and huge IDs | 2 books (one borrowed, one ID 2**80), 1 user | Reloaded library identical; no warnings | (2, 1) | PASS |
| S02 | Load when the data file does not exist | nonexistent path | Empty library, no warnings | 'empty library' | PASS |
| S03 | Save and load an empty library | Library() | Empty library | 'empty library' | PASS |
| S04 | Load a corrupt (non-JSON) file | file text 'not json {' | StorageError | 'StorageError raised' | PASS |
| S05 | Load a JSON file with the wrong structure | file text '[1, 2, 3]' | StorageError | 'StorageError raised' | PASS |
| S06 | Load skips invalid and duplicate records | 1 good book, same ID again, empty title, missing field, ID 0, text instead of object, borrower that does not exist | Only the good book loads; 6 warnings | (1, 6) | PASS |
| S07 | Load a file with null/missing sections | '{"books": null}' | Empty library, no crash | 'empty library' | PASS |
| S08 | Save when the path cannot be written | path whose parent is an existing FILE | StorageError | 'StorageError raised' | PASS |
| S09 | Saving leaves no temporary file behind | save_library(...) | Only data.json exists in folder | ['data.json'] | PASS |

ID prefixes: L = Library rules, A = Algorithms, S = Storage, M = Menu input handling.
