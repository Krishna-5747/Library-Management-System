# Implementation
Python 3.9+, standard library only. Encapsulation via private attributes and validated properties; snake_case names; docstrings on every function; custom exceptions caught in one place in `LibraryApp.run`. Saving uses a temporary file then `os.replace`. Loading skips invalid/duplicate records and reports warnings.
