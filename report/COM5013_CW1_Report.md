# COM5013 CW1: Library Management System – Data Structure and Algorithm Report

## 1. Introduction and project scenario

The Library Management System (LMS) models the daily work of a university library. Its purpose is to let library staff, the intended users, record books and members, lend and return books, and locate items quickly. Main features are: adding, updating, deleting, displaying and searching books (by ID and by title); registering and listing users; borrowing and returning; listing borrowed and available books; and saving data between sessions.

Functional requirements are: unique positive integer IDs for books and users; validation of every input; refusing to borrow an unavailable book or return a book that is not on loan; and persistent storage. Each record is small (ID, title, author, year, borrower), and a university library may hold thousands of items, so the design must stay fast as the collection grows. Desk staff mostly look up books by ID (borrowing and returning), search by title less often, and write data rarely. The collection is held in memory and saved to a JSON file after each change.

## 2. Data structures and algorithm alternatives

**List versus dictionary.** A Python list keeps order and suits display, but finding a book by ID means scanning it, which is O(n) (Python Software Foundation, no date). A dictionary (hash map) maps an ID directly to its Book in O(1) on average, although this assumes few hash collisions and degrades to O(n) in the worst case (Python Software Foundation, no date). Collisions can be handled by separate chaining or open addressing (Cormen et al., 2022; Sedgewick and Wayne, 2011); the built-in dictionary manages this, so writing my own table would add complexity without helping the requirements. The costs are extra memory and no title ordering.

**Linear versus binary search.** Linear search needs no ordering and supports partial matches such as "algo" inside a title, but costs O(n). Binary search takes O(log n), yet requires sorted data and exact comparisons, and sorting costs O(n log n) first (Cormen et al., 2022). It therefore pays off only when one sorted collection serves many searches.

**Bubble versus merge sort.** Bubble Sort is simple and in place, and with an early-exit check it is O(n) on sorted input, but O(n²) on average and in the worst case. For 200 records that is trivial; for a million it needs about 5 × 10¹¹ comparisons. In my benchmark, 4,000 integers took 0.84 s with Bubble Sort and 0.013 s with Merge Sort. Merge Sort is O(n log n) in every case and is stable, so books with equal titles keep their original order, at the price of O(n) extra memory (Cormen et al., 2022; Sedgewick and Wayne, 2011).

**Other options.** A linked list inserts cheaply at a known position, but this library never inserts mid-collection, and a linked list cannot be binary searched. A balanced search tree would keep titles ordered with O(log n) updates, but is considerably harder to build and explain.

## 3. Big O performance analysis

Let n be the number of books. Costs below follow Cormen et al. (2022) and Python Software Foundation (no date).

| Operation | Structure / algorithm | Best | Average | Worst |
|---|---|---|---|---|
| Search by ID | Dictionary | O(1) | O(1) | O(n) |
| Search by ID | List, linear search | O(1) | O(n) | O(n) |
| Search by title | Binary search (sorted list) | O(1) | O(log n) | O(log n) |
| Sorting | Bubble Sort | O(n) | O(n²) | O(n²) |
| Sorting | Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Insertion | Dictionary | O(1) | O(1) | O(n) |
| Insertion | Append to list | O(1) | O(1) amortised | O(n) |
| Insertion | Into sorted list | O(log n) | O(n) | O(n) |
| Deletion | Dictionary | O(1) | O(1) | O(n) |
| Deletion | List, by value | O(1) | O(n) | O(n) |
| Retrieval | Dictionary by key | O(1) | O(1) | O(n) |
| Retrieval | List by index | O(1) | O(1) | O(1) |

Performance matters as the collection grows because every borrow and return begins with a lookup. At one million books, a scan checks up to one million records per transaction, whereas a dictionary lookup does not grow with n on average. My measurements on one million sorted integers showed 0.055 s for a linear scan against 0.00002 s for binary search, and 3.8 s to merge sort one million integers. Sorting is therefore affordable occasionally, but not before every search.

## 4. Justification of selected data structures and algorithms

**Dictionaries for books and users.** Borrowing, returning, updating, deleting and duplicate-ID checks all begin with an ID lookup, so O(1) average access fits the busiest operations. Duplicate detection becomes a single key test.

**Lists for collections.** Displaying, filtering available or borrowed books, and searching by title all need to visit every record, so lists built from the dictionary's values are appropriate.

**Linear search for partial title search.** Users rarely remember a full title, and a substring match cannot use binary search. A single O(n) pass is acceptable at library scale. My implementation returns every match, so it scans the whole list.

**Merge Sort for ordered display.** It guarantees O(n log n) regardless of input order and is stable, so duplicate titles retain a predictable order. Both sorts and searches are written by hand, with Bubble Sort kept only for comparison and testing.

**Binary search for exact title lookup.** After sorting by case-folded title, a modified binary search returns the first match, then neighbouring entries are collected so duplicate copies are all found. Critically, sorting on every query makes one exact search cost O(n log n), worse than a linear scan; the structure only pays off if the sorted list is reused. Caching it between changes would fix this, and is the main improvement I would make.

**Trade-offs and scalability.** The design trades memory (two collections) for speed. Python integers have no fixed width, so IDs beyond 64 bits work, and I tested 100,000 books and one million sorted integers. JSON storage is easy to inspect but rewrites the whole file on each change, so a database would suit far larger collections. Input validation, custom exceptions and 59 automated tests support usability and reliability.

## 5. Conclusion

A dictionary gives constant-time access for the frequent ID-based operations, lists support display and scanning, linear search handles flexible title matching, and Merge Sort with binary search provides ordered display and exact lookup. Each choice was compared against alternatives using Big O analysis, measured timings and the library's actual workload. The main limitation is repeated sorting for exact searches, which caching would remove.

## Reference list

Cormen, T.H., Leiserson, C.E., Rivest, R.L. and Stein, C. (2022) *Introduction to algorithms*. 4th edn. Cambridge, MA: MIT Press.

Python Software Foundation (no date) *Time complexity of operations on built-in types*. Available at: https://docs.python.org/3/builtins/time-complexity.html (Accessed: 3 December 2026).

Sedgewick, R. and Wayne, K. (2011) *Algorithms*. 4th edn. Upper Saddle River, NJ: Addison-Wesley.
