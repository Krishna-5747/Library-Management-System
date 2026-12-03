"""Saving and loading the library as a JSON file."""

import json
import os

from exceptions import LibraryError, StorageError
from library import Library
from models import Book, User

DEFAULT_PATH = os.path.join("data", "library_data.json")


def save_library(library, path=DEFAULT_PATH):
    """Write the library to disk.

    We write to a temporary file first and then replace the real file, so
    a crash half-way through cannot leave a broken data file.
    """
    data = {"users": [user.to_dict() for user in library.get_users()],
            "books": [book.to_dict() for book in library.get_all_books()]}
    temp_path = path + ".tmp"
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        os.replace(temp_path, path)
    except OSError as error:
        raise StorageError(f"Could not save data: {error}") from error


def load_library(path=DEFAULT_PATH):
    """Read the library from disk.

    Returns (library, warnings). A missing file gives an empty library.
    Invalid or duplicate records are skipped and described in warnings.
    A file that is not valid JSON raises StorageError.
    """
    library = Library()
    warnings = []
    if not os.path.exists(path):
        return library, warnings
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError) as error:   # JSONDecodeError is a ValueError
        raise StorageError(f"Could not read data file: {error}") from error
    if not isinstance(data, dict):
        raise StorageError("Data file has the wrong format.")

    for number, record in enumerate(_as_list(data.get("users")), start=1):
        try:
            user = User.from_dict(record)
            library.register_user(user.user_id, user.name, user.email)
        except LibraryError as error:
            warnings.append(f"Skipped user record {number}: {error}")

    for number, record in enumerate(_as_list(data.get("books")), start=1):
        try:
            book = Book.from_dict(record)
            if book.borrowed_by is not None:
                library.get_user(book.borrowed_by)   # borrower must exist
            library.add_existing_book(book)
        except LibraryError as error:
            warnings.append(f"Skipped book record {number}: {error}")
    return library, warnings


def _as_list(value):
    """Treat a missing or wrong-typed section as an empty list."""
    return value if isinstance(value, list) else []
