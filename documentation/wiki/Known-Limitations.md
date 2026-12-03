# Known Limitations
* No due dates, fines, reservations, or per-user loan limits.
* Exact-title search re-sorts on every query (O(n log n)); caching a sorted list would fix this.
* The whole JSON file is rewritten after each change (O(n)); not suitable for millions of records or several users at once.
* Dictionary is Python's built-in; no custom hash table or collision handling was written.
* Users cannot be edited or deleted; no authentication.
* Title search is case-insensitive but does not ignore accents or fix typos.
* Merge sort is recursive and copies lists (O(n) extra memory); 1,000,000 items took about 4 s on the test machine.
