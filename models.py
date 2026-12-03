"""Data models (Book and User) with validation and encapsulation."""

import datetime

from exceptions import BorrowError, InvalidRecordError

MAX_TEXT_LENGTH = 200
MIN_YEAR = 1000


def validate_id(value, label):
    """Return value if it is a positive whole number, else raise.

    Python ints have no size limit, so IDs larger than 64 bits are fine.
    bool is rejected because True/False are technically ints in Python.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvalidRecordError(f"{label} must be a whole number.")
    if value <= 0:
        raise InvalidRecordError(f"{label} must be greater than zero.")
    return value


def validate_text(value, label):
    """Return the stripped text if it is a non-empty string, else raise."""
    if not isinstance(value, str):
        raise InvalidRecordError(f"{label} must be text.")
    cleaned = value.strip()
    if not cleaned:
        raise InvalidRecordError(f"{label} cannot be empty.")
    if len(cleaned) > MAX_TEXT_LENGTH:
        raise InvalidRecordError(
            f"{label} cannot be longer than {MAX_TEXT_LENGTH} characters.")
    return cleaned


def validate_year(value):
    """Return value if it is a plausible publication year, else raise."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvalidRecordError("Year must be a whole number.")
    current_year = datetime.date.today().year
    if not MIN_YEAR <= value <= current_year:
        raise InvalidRecordError(
            f"Year must be between {MIN_YEAR} and {current_year}.")
    return value


class Book:
    """A library book. The ID never changes; other fields are validated."""

    def __init__(self, book_id, title, author, year, borrowed_by=None):
        self._book_id = validate_id(book_id, "Book ID")
        self._title = validate_text(title, "Title")
        self._author = validate_text(author, "Author")
        self._year = validate_year(year)
        self._borrowed_by = None
        if borrowed_by is not None:
            self._borrowed_by = validate_id(borrowed_by, "Borrower ID")

    # --- read-only / validated properties (encapsulation) ---
    @property
    def book_id(self):
        return self._book_id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = validate_text(value, "Title")

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        self._author = validate_text(value, "Author")

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        self._year = validate_year(value)

    @property
    def borrowed_by(self):
        """The ID of the user holding the book, or None if on the shelf."""
        return self._borrowed_by

    def is_available(self):
        return self._borrowed_by is None

    # --- borrowing state ---
    def mark_borrowed(self, user_id):
        if not self.is_available():
            raise BorrowError(f"Book {self._book_id} is already borrowed.")
        self._borrowed_by = validate_id(user_id, "User ID")

    def mark_returned(self):
        if self.is_available():
            raise BorrowError(f"Book {self._book_id} was not borrowed.")
        self._borrowed_by = None

    # --- saving / loading ---
    def to_dict(self):
        return {"book_id": self._book_id, "title": self._title,
                "author": self._author, "year": self._year,
                "borrowed_by": self._borrowed_by}

    @classmethod
    def from_dict(cls, data):
        """Build a Book from a dict; raise InvalidRecordError if bad."""
        if not isinstance(data, dict):
            raise InvalidRecordError("Book record must be an object.")
        try:
            return cls(data["book_id"], data["title"], data["author"],
                       data["year"], data.get("borrowed_by"))
        except KeyError as error:
            raise InvalidRecordError(f"Missing field {error}.") from error

    def __str__(self):
        status = ("Available" if self.is_available()
                  else f"Borrowed by user {self._borrowed_by}")
        return (f"[{self._book_id}] {self._title} by {self._author} "
                f"({self._year}) - {status}")


class User:
    """A registered library member."""

    def __init__(self, user_id, name, email):
        self._user_id = validate_id(user_id, "User ID")
        self._name = validate_text(name, "Name")
        self._email = self._validate_email(email)

    @staticmethod
    def _validate_email(value):
        email = validate_text(value, "Email")
        local, _, domain = email.partition("@")
        if not local or "@" in domain or "." not in domain \
                or domain.startswith(".") or domain.endswith(".") \
                or " " in email:
            raise InvalidRecordError("Email address is not valid.")
        return email

    @property
    def user_id(self):
        return self._user_id

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    def to_dict(self):
        return {"user_id": self._user_id, "name": self._name,
                "email": self._email}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise InvalidRecordError("User record must be an object.")
        try:
            return cls(data["user_id"], data["name"], data["email"])
        except KeyError as error:
            raise InvalidRecordError(f"Missing field {error}.") from error

    def __str__(self):
        return f"[{self._user_id}] {self._name} <{self._email}>"
