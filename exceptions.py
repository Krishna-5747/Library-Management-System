"""Custom exceptions used by the Library Management System."""


class LibraryError(Exception):
    """Base class for every error raised on purpose by the library code."""


class InvalidRecordError(LibraryError):
    """Raised when a book or user has missing or invalid values."""


class DuplicateIdError(LibraryError):
    """Raised when a book or user ID is already in use."""


class NotFoundError(LibraryError):
    """Raised when a book or user ID does not exist."""


class BorrowError(LibraryError):
    """Raised when a borrow, return or delete is not allowed."""


class StorageError(LibraryError):
    """Raised when the data file cannot be read or written."""
