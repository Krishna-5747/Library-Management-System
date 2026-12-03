"""The Library class: all business rules live here (no input/output)."""

from algorithms import binary_search, linear_search, merge_sort
from exceptions import (BorrowError, DuplicateIdError, InvalidRecordError,
                        NotFoundError)
from models import Book, User, validate_id, validate_text


class Library:
    """Stores books and users in dictionaries (hash maps) keyed by ID.

    The dict gives O(1) average lookup by ID. Lists are built from the
    dict's values when we need to display, search by title or sort.
    """

    def __init__(self):
        self._books = {}   # book_id -> Book
        self._users = {}   # user_id -> User

    # ---------------- books ----------------
    def add_book(self, book_id, title, author, year):
        """Add a new book. Raises DuplicateIdError if the ID exists."""
        book = Book(book_id, title, author, year)   # validates everything
        self.add_existing_book(book)
        return book

    def add_existing_book(self, book):
        """Insert a ready-made Book (used when loading from file)."""
        if book.book_id in self._books:
            raise DuplicateIdError(f"Book ID {book.book_id} already exists.")
        self._books[book.book_id] = book

    def get_book(self, book_id):
        """Find a book by ID using the hash map: O(1) average."""
        validate_id(book_id, "Book ID")
        if book_id not in self._books:
            raise NotFoundError(f"No book with ID {book_id}.")
        return self._books[book_id]

    def find_books_by_title(self, text):
        """Partial, case-insensitive title search using Linear Search.

        The books are not sorted by title and a partial match cannot use
        binary search, so a linear scan is the right tool: O(n).
        """
        wanted = validate_text(text, "Search text").casefold()
        return linear_search(
            self.get_all_books(),
            lambda book: wanted in book.title.casefold())

    def find_books_by_exact_title(self, title):
        """Exact (case-insensitive) title search: Merge Sort + Binary Search.

        Sort once with merge_sort (O(n log n)), then binary_search finds
        the first match in O(log n). Several copies may share a title, so
        we collect the neighbouring items that also match.
        """
        wanted = validate_text(title, "Title").casefold()
        sorted_books = self.get_books_sorted_by_title()
        first = binary_search(sorted_books, wanted,
                              key=lambda book: book.title.casefold())
        results = []
        if first == -1:
            return results
        index = first
        while (index < len(sorted_books)
               and sorted_books[index].title.casefold() == wanted):
            results.append(sorted_books[index])
            index += 1
        return results

    def update_book(self, book_id, title=None, author=None, year=None):
        """Update any of title/author/year. All-or-nothing: if one new
        value is invalid, the book is left unchanged."""
        book = self.get_book(book_id)
        if title is None and author is None and year is None:
            raise InvalidRecordError("Nothing to update.")
        new_title = book.title if title is None else title
        new_author = book.author if author is None else author
        new_year = book.year if year is None else year
        # Build a throw-away Book first: this validates every new value
        # before we touch the real record.
        Book(book.book_id, new_title, new_author, new_year)
        if title is not None:
            book.title = title
        if author is not None:
            book.author = author
        if year is not None:
            book.year = year
        return book

    def delete_book(self, book_id):
        """Delete a book. A borrowed book cannot be deleted."""
        book = self.get_book(book_id)
        if not book.is_available():
            raise BorrowError(
                f"Book {book_id} is on loan and cannot be deleted.")
        del self._books[book_id]

    # ---------------- users ----------------
    def register_user(self, user_id, name, email):
        user = User(user_id, name, email)
        if user.user_id in self._users:
            raise DuplicateIdError(f"User ID {user_id} already exists.")
        self._users[user.user_id] = user
        return user

    def get_user(self, user_id):
        validate_id(user_id, "User ID")
        if user_id not in self._users:
            raise NotFoundError(f"No user with ID {user_id}.")
        return self._users[user_id]

    def get_users(self):
        return list(self._users.values())

    # ---------------- borrowing ----------------
    def borrow_book(self, book_id, user_id):
        """Lend a book to a registered user if it is available."""
        book = self.get_book(book_id)
        user = self.get_user(user_id)
        book.mark_borrowed(user.user_id)   # raises if already borrowed
        return book

    def return_book(self, book_id):
        """Return a borrowed book. Raises if it was not on loan."""
        book = self.get_book(book_id)
        book.mark_returned()
        return book

    # ---------------- collections (lists) ----------------
    def get_all_books(self):
        return list(self._books.values())

    def get_books_sorted_by_title(self):
        return merge_sort(self.get_all_books(),
                          key=lambda book: book.title.casefold())

    def get_available_books(self):
        return [book for book in self._books.values() if book.is_available()]

    def get_borrowed_books(self):
        return [book for book in self._books.values()
                if not book.is_available()]
