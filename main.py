"""
main.py — entry point for the Personal Library Tracker.

Your tasks:
    1. Import the Book class from book.py.
    2. Create at least 3 Book instances with different data.
    3. Print each one to verify your __str__ method works.

Try varying the fields: leave rating/status as defaults for some,
set them explicitly for others.
"""

from book import Book


def main():
    # Create all the books
    book1 = Book("The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy", 4.5, "read")

    # Add them to the books list
    books = [book1]

    print("=== My Library ===\n")
    for book in books:
        print(book)


if __name__ == "__main__":
    main()
