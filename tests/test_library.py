"""Tests for the Library class (business rules)."""

from exceptions import (BorrowError, DuplicateIdError, InvalidRecordError,
                        NotFoundError)
from library import Library
from tests.base import RecordedTestCase

BIG_ID = 2 ** 64 + 5          # larger than an unsigned 64-bit integer
HUGE_ID = 2 ** 200


def make_library():
    """A small library with 3 books and 1 user used by many tests."""
    library = Library()
    library.add_book(1, "Python Basics", "A. Smith", 2015)
    library.add_book(2, "Data Structures", "B. Jones", 2010)
    library.add_book(3, "Algorithms Unlocked", "C. Brown", 2013)
    library.register_user(10, "Alice", "alice@example.com")
    return library


class LibraryTests(RecordedTestCase):

    def test_add_valid_book(self):
        """L01 | Add a valid book | add_book(1, 'Python Basics', 'A. Smith', 2015) | Book stored; 1 book in library"""
        library = Library()
        book = library.add_book(1, "Python Basics", "A. Smith", 2015)
        self.assertEqual(len(library.get_all_books()), 1)
        self.assertEqual(book.title, "Python Basics")
        self.record((len(library.get_all_books()), book.title))

    def test_add_duplicate_id(self):
        """L02 | Add a duplicate book ID | add_book(1, ...) twice | DuplicateIdError; still 1 book"""
        library = Library()
        library.add_book(1, "First", "A", 2000)
        with self.assertRaises(DuplicateIdError):
            library.add_book(1, "Second", "B", 2001)
        self.assertEqual(len(library.get_all_books()), 1)
        self.assertEqual(library.get_book(1).title, "First")
        self.record("DuplicateIdError raised; original kept")

    def test_search_existing_id(self):
        """L03 | Search for an existing book by ID | get_book(2) | Returns 'Data Structures'"""
        book = make_library().get_book(2)
        self.assertEqual(book.title, "Data Structures")
        self.record(book.title)

    def test_search_missing_id(self):
        """L04 | Search for a nonexistent book ID | get_book(999) | NotFoundError"""
        with self.assertRaises(NotFoundError):
            make_library().get_book(999)
        self.record("NotFoundError raised")

    def test_borrow_available_book(self):
        """L05 | Borrow an available book | borrow_book(1, user 10) | Book not available; borrowed_by = 10"""
        library = make_library()
        library.borrow_book(1, 10)
        book = library.get_book(1)
        self.assertFalse(book.is_available())
        self.assertEqual(book.borrowed_by, 10)
        self.record((book.is_available(), book.borrowed_by))

    def test_borrow_already_borrowed(self):
        """L06 | Borrow an already borrowed book | borrow_book(1, 10) twice | BorrowError on 2nd call"""
        library = make_library()
        library.register_user(11, "Bob", "bob@example.com")
        library.borrow_book(1, 10)
        with self.assertRaises(BorrowError):
            library.borrow_book(1, 11)
        self.assertEqual(library.get_book(1).borrowed_by, 10)
        self.record("BorrowError raised; borrower still 10")

    def test_return_borrowed_book(self):
        """L07 | Return a borrowed book | borrow_book(1, 10) then return_book(1) | Book available again"""
        library = make_library()
        library.borrow_book(1, 10)
        library.return_book(1)
        self.assertTrue(library.get_book(1).is_available())
        self.record(library.get_book(1).is_available())

    def test_return_never_borrowed(self):
        """L08 | Return a book that was never borrowed | return_book(1) | BorrowError"""
        with self.assertRaises(BorrowError):
            make_library().return_book(1)
        self.record("BorrowError raised")

    def test_delete_book(self):
        """L09 | Delete a book | delete_book(1) | Book removed; 2 left; ID 1 not found"""
        library = make_library()
        library.delete_book(1)
        self.assertEqual(len(library.get_all_books()), 2)
        with self.assertRaises(NotFoundError):
            library.get_book(1)
        self.record(len(library.get_all_books()))

    def test_delete_borrowed_book_rejected(self):
        """L10 | Delete a borrowed book | borrow_book(1, 10) then delete_book(1) | BorrowError; book kept"""
        library = make_library()
        library.borrow_book(1, 10)
        with self.assertRaises(BorrowError):
            library.delete_book(1)
        self.assertEqual(len(library.get_all_books()), 3)
        self.record("BorrowError raised; 3 books remain")

    def test_empty_library(self):
        """L11 | Operations on an empty library | Library() with no data | Empty lists; searches find nothing; no crash"""
        library = Library()
        self.assertEqual(library.get_all_books(), [])
        self.assertEqual(library.get_available_books(), [])
        self.assertEqual(library.get_borrowed_books(), [])
        self.assertEqual(library.get_books_sorted_by_title(), [])
        self.assertEqual(library.find_books_by_title("a"), [])
        self.assertEqual(library.find_books_by_exact_title("a"), [])
        self.assertEqual(library.get_users(), [])
        self.record("All results empty")

    def test_invalid_text_values(self):
        """L12 | Empty, blank, None and non-text title/author | add_book(1, '', ...), '   ', None, 123 | InvalidRecordError each time; nothing stored"""
        library = Library()
        for bad in ("", "   ", None, 123):
            with self.assertRaises(InvalidRecordError):
                library.add_book(1, bad, "Author", 2000)
            with self.assertRaises(InvalidRecordError):
                library.add_book(1, "Title", bad, 2000)
        self.assertEqual(library.get_all_books(), [])
        self.record("8 invalid values rejected")

    def test_invalid_ids(self):
        """L13 | Zero, negative, text, float, bool and None IDs | add_book(0), (-5), ('7'), (1.5), (True), (None) | InvalidRecordError each time"""
        library = Library()
        for bad in (0, -5, "7", 1.5, True, None):
            with self.assertRaises(InvalidRecordError):
                library.add_book(bad, "Title", "Author", 2000)
        self.assertEqual(library.get_all_books(), [])
        self.record("6 invalid IDs rejected")

    def test_invalid_years(self):
        """L14 | Invalid years (boundaries) | year = 999, 0, -1, 9999, 'abc', None, 1000 | First six rejected; 1000 accepted"""
        library = Library()
        for bad in (999, 0, -1, 9999, "abc", None):
            with self.assertRaises(InvalidRecordError):
                library.add_book(1, "Title", "Author", bad)
        library.add_book(1, "Oldest allowed", "Author", 1000)
        self.assertEqual(len(library.get_all_books()), 1)
        self.record("6 rejected, boundary year 1000 accepted")

    def test_ids_larger_than_64_bits(self):
        """L15 | IDs larger than 64 bits | add 2**64+5 and 2**200, search, borrow, return | All operations work"""
        library = Library()
        library.add_book(BIG_ID, "Big One", "A", 2000)
        library.add_book(HUGE_ID, "Huge One", "B", 2001)
        library.register_user(BIG_ID, "Big User", "big@example.com")
        self.assertEqual(library.get_book(BIG_ID).title, "Big One")
        library.borrow_book(HUGE_ID, BIG_ID)
        self.assertEqual(library.get_book(HUGE_ID).borrowed_by, BIG_ID)
        library.return_book(HUGE_ID)
        self.assertTrue(library.get_book(HUGE_ID).is_available())
        self.record((BIG_ID, HUGE_ID))

    def test_update_book(self):
        """L16 | Update book details | update_book(1, title='New', year=2020) | Title and year changed; author unchanged"""
        library = make_library()
        library.update_book(1, title="New", year=2020)
        book = library.get_book(1)
        self.assertEqual((book.title, book.author, book.year),
                         ("New", "A. Smith", 2020))
        self.record((book.title, book.author, book.year))

    def test_update_missing_book(self):
        """L17 | Update a nonexistent book | update_book(999, title='X') | NotFoundError"""
        with self.assertRaises(NotFoundError):
            make_library().update_book(999, title="X")
        self.record("NotFoundError raised")

    def test_update_invalid_leaves_book_unchanged(self):
        """L18 | Update with one valid and one invalid value | update_book(1, title='Valid', year=3000) | InvalidRecordError; title NOT changed"""
        library = make_library()
        with self.assertRaises(InvalidRecordError):
            library.update_book(1, title="Valid", year=3000)
        self.assertEqual(library.get_book(1).title, "Python Basics")
        self.record("Rejected; title still 'Python Basics'")

    def test_update_with_nothing(self):
        """L19 | Update with no new values | update_book(1) | InvalidRecordError"""
        with self.assertRaises(InvalidRecordError):
            make_library().update_book(1)
        self.record("InvalidRecordError raised")

    def test_register_users(self):
        """L20 | Register users: valid, duplicate, bad email | register 11 valid; 10 again; 'no-at-sign' | Valid stored; duplicate and bad email rejected"""
        library = make_library()
        library.register_user(11, "Bob", "bob@example.com")
        with self.assertRaises(DuplicateIdError):
            library.register_user(10, "Clone", "clone@example.com")
        for bad_email in ("no-at-sign", "a@b", "@x.com", "a@.com", "a b@x.com", ""):
            with self.assertRaises(InvalidRecordError):
                library.register_user(12, "Eve", bad_email)
        self.assertEqual(len(library.get_users()), 2)
        self.record("2 users stored")

    def test_borrow_unknown_book_or_user(self):
        """L21 | Borrow with unknown book ID or unknown user ID | borrow_book(999, 10); borrow_book(1, 999) | NotFoundError both times; book stays available"""
        library = make_library()
        with self.assertRaises(NotFoundError):
            library.borrow_book(999, 10)
        with self.assertRaises(NotFoundError):
            library.borrow_book(1, 999)
        self.assertTrue(library.get_book(1).is_available())
        self.record("NotFoundError x2; book 1 available")

    def test_partial_title_search(self):
        """L22 | Partial title search (linear search) | 'ALGO' (mixed case), 'zzz' | 1 match for 'ALGO'; 0 for 'zzz'"""
        library = make_library()
        found = library.find_books_by_title("ALGO")
        self.assertEqual([book.book_id for book in found], [3])
        self.assertEqual(library.find_books_by_title("zzz"), [])
        with self.assertRaises(InvalidRecordError):
            library.find_books_by_title("   ")
        self.record([book.book_id for book in found])

    def test_exact_title_search_with_duplicates(self):
        """L23 | Exact title search (merge sort + binary search) with duplicate titles | 3 copies of 'Dune' among 6 books; search 'dune', 'Missing' | IDs [2, 4, 6] for 'dune'; [] for 'Missing'"""
        library = Library()
        for book_id, title in ((1, "Zebra"), (2, "Dune"), (3, "Alpha"),
                               (4, "DUNE"), (5, "Moon"), (6, "dune")):
            library.add_book(book_id, title, "Author", 2000)
        found = library.find_books_by_exact_title("dune")
        self.assertEqual([book.book_id for book in found], [2, 4, 6])
        self.assertEqual(library.find_books_by_exact_title("Missing"), [])
        self.record([book.book_id for book in found])

    def test_available_and_borrowed_lists(self):
        """L24 | Available and borrowed lists stay consistent | borrow book 1, then list both | Borrowed [1]; available [2, 3]; after return borrowed []"""
        library = make_library()
        library.borrow_book(1, 10)
        self.assertEqual([b.book_id for b in library.get_borrowed_books()], [1])
        self.assertEqual([b.book_id for b in library.get_available_books()], [2, 3])
        library.return_book(1)
        self.assertEqual(library.get_borrowed_books(), [])
        self.record("lists consistent")

    def test_sorted_by_title(self):
        """L25 | Books displayed sorted by title | Titles: Python Basics, Data Structures, Algorithms Unlocked | Order: Algorithms, Data, Python"""
        titles = [b.title for b in make_library().get_books_sorted_by_title()]
        self.assertEqual(titles, ["Algorithms Unlocked", "Data Structures",
                                  "Python Basics"])
        self.record(titles)

    def test_large_library(self):
        """L26 | Large library of 100,000 books | add 100,000 books; lookup ID 99,999; borrow; sort by title | Counts correct; lookup, borrow and sorted order correct"""
        library = Library()
        library.register_user(1, "Alice", "alice@example.com")
        total = 100_000
        for number in range(1, total + 1):
            library.add_book(number, f"Title {total - number:06d}", "A", 2000)
        self.assertEqual(len(library.get_all_books()), total)
        self.assertEqual(library.get_book(99_999).title, "Title 000001")
        library.borrow_book(99_999, 1)
        self.assertEqual(len(library.get_borrowed_books()), 1)
        ordered = library.get_books_sorted_by_title()
        self.assertEqual(ordered[0].title, "Title 000000")
        self.assertEqual(ordered[-1].title, f"Title {total - 1:06d}")
        self.record(f"{total} books handled")
