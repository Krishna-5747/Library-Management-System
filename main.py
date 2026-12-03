"""Menu-driven console interface for the Library Management System."""

from exceptions import LibraryError, StorageError
from storage import DEFAULT_PATH, load_library, save_library


def read_text(prompt):
    """Ask until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  Input cannot be empty. Please try again.")


def read_int(prompt, minimum=None, maximum=None):
    """Ask until the user types a whole number inside the allowed range."""
    while True:
        raw = input(prompt).strip()
        try:
            number = int(raw)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if minimum is not None and number < minimum:
            print(f"  The number must be at least {minimum}.")
        elif maximum is not None and number > maximum:
            print(f"  The number must be at most {maximum}.")
        else:
            return number


def print_books(books, empty_message="No books to show."):
    if not books:
        print(empty_message)
        return
    for book in books:
        print("  " + str(book))
    print(f"  ({len(books)} book(s))")


class LibraryApp:
    """Connects the menu to the Library and saves after every change."""

    MENU = (
        "\n===== LIBRARY MANAGEMENT SYSTEM =====\n"
        " 1. Add a book\n"
        " 2. Display all books\n"
        " 3. Search book by ID\n"
        " 4. Search books by title (partial match)\n"
        " 5. Find books by exact title (binary search)\n"
        " 6. Update a book\n"
        " 7. Delete a book\n"
        " 8. Register a user\n"
        " 9. Display users\n"
        "10. Borrow a book\n"
        "11. Return a book\n"
        "12. Display borrowed books\n"
        "13. Display available books\n"
        "14. Display books sorted by title (merge sort)\n"
        " 0. Save and exit"
    )

    def __init__(self, library, path=DEFAULT_PATH):
        self.library = library
        self.path = path
        self.actions = {
            1: self.add_book, 2: self.display_books, 3: self.search_by_id,
            4: self.search_by_title, 5: self.search_exact_title,
            6: self.update_book, 7: self.delete_book,
            8: self.register_user, 9: self.display_users,
            10: self.borrow_book, 11: self.return_book,
            12: self.display_borrowed, 13: self.display_available,
            14: self.display_sorted,
        }
        # Actions that change data and therefore trigger a save.
        self.saving_actions = {1, 6, 7, 8, 10, 11}

    def run(self):
        """Main loop. Every library error is caught and shown politely."""
        while True:
            print(self.MENU)
            try:
                choice = read_int("Choose an option (0-14): ", 0, 14)
                if choice == 0:
                    save_library(self.library, self.path)
                    print("Data saved. Goodbye!")
                    return
                self.actions[choice]()
                if choice in self.saving_actions:
                    save_library(self.library, self.path)
            except LibraryError as error:
                print(f"  Error: {error}")
            except (EOFError, KeyboardInterrupt):
                print("\nInput closed. Saving and exiting.")
                try:
                    save_library(self.library, self.path)
                except LibraryError as error:
                    print(f"  Error: {error}")
                return

    # --- menu actions ---
    def add_book(self):
        book_id = read_int("Book ID (positive number): ", 1)
        title = read_text("Title: ")
        author = read_text("Author: ")
        year = read_int("Year published: ")
        self.library.add_book(book_id, title, author, year)
        print("  Book added.")

    def display_books(self):
        print_books(self.library.get_all_books(), "The library has no books.")

    def search_by_id(self):
        book_id = read_int("Book ID: ", 1)
        print("  " + str(self.library.get_book(book_id)))

    def search_by_title(self):
        text = read_text("Part of the title: ")
        print_books(self.library.find_books_by_title(text),
                    "No titles match that text.")

    def search_exact_title(self):
        title = read_text("Exact title: ")
        print_books(self.library.find_books_by_exact_title(title),
                    "No book has exactly that title.")

    def update_book(self):
        book_id = read_int("Book ID to update: ", 1)
        book = self.library.get_book(book_id)
        print("  Current: " + str(book))
        print("  Press Enter to keep a value unchanged.")
        title = input("  New title: ").strip() or None
        author = input("  New author: ").strip() or None
        year = None
        year_text = input("  New year: ").strip()
        if year_text:
            try:
                year = int(year_text)
            except ValueError:
                print("  Year must be a whole number. Nothing changed.")
                return
        self.library.update_book(book_id, title, author, year)
        print("  Book updated.")

    def delete_book(self):
        book_id = read_int("Book ID to delete: ", 1)
        self.library.delete_book(book_id)
        print("  Book deleted.")

    def register_user(self):
        user_id = read_int("User ID (positive number): ", 1)
        name = read_text("Name: ")
        email = read_text("Email: ")
        self.library.register_user(user_id, name, email)
        print("  User registered.")

    def display_users(self):
        users = self.library.get_users()
        if not users:
            print("No users registered.")
            return
        for user in users:
            print("  " + str(user))

    def borrow_book(self):
        book_id = read_int("Book ID to borrow: ", 1)
        user_id = read_int("Your user ID: ", 1)
        self.library.borrow_book(book_id, user_id)
        print("  Book borrowed. Enjoy!")

    def return_book(self):
        book_id = read_int("Book ID to return: ", 1)
        self.library.return_book(book_id)
        print("  Book returned. Thank you!")

    def display_borrowed(self):
        print_books(self.library.get_borrowed_books(),
                    "No books are currently borrowed.")

    def display_available(self):
        print_books(self.library.get_available_books(),
                    "No books are currently available.")

    def display_sorted(self):
        print_books(self.library.get_books_sorted_by_title(),
                    "The library has no books.")


def main():
    try:
        library, warnings = load_library()
    except StorageError as error:
        print(f"Error: {error}")
        print("Fix or delete the data file, then run the program again.")
        return
    for warning in warnings:
        print("Warning: " + warning)
    LibraryApp(library).run()


if __name__ == "__main__":
    main()
