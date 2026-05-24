"""
book.py — defines the Book class for the Personal Library Tracker.

Your task:
    1. Add the missing attributes to the Book class:
       - genre (str)
       - rating (float, default 0.0)
       - status (str, default "to-read")
 """


class Book:
    """Represents a single book in the personal library."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return (
            f"{self.title} by {self.author} ({self.year}) "
            f"[{self.genre}] — {self.rating}/5 ({self.status})"
        )
