# Personal Library Tracker

A console-based Python application where you build a personal media tracker for books.

**Student name:** *(write your name here)*

**I am tracking:** Books (we can change this to Games/Films/something else)

## How to Run

```bash
python main.py
```

## Project Structure

```
├── book.py      # Book class — your core data model
├── main.py      # Entry point — creates and displays books
├── .gitignore   # Files and folders git should ignore
└── README.md    # This file
```

---

## Session 1 — Tasks

### 1. Complete the Book class (`book.py`)

The file already has a partial `Book` class with `title`, `author`, and `year`. You need to:

- Add the missing attributes listed in the docstring: `genre`, `rating`, and `status`.
- Give `rating` a default value of `0.0` and `status` a default value of `"to-read"`.
- Make sure `__str__` works with all six attributes.

### 2. Demonstrate it in `main.py`

- Create at least 3 `Book` instances with different data.
- Use default values for some books (e.g., a book you haven't read yet — no rating, status stays `"to-read"`).
- Print all of them.

Expected output should look something like:

```
=== My Library ===

The Hobbit by J.R.R. Tolkien (1937) [Fantasy] — 4.5/5 (read)
Dune by Frank Herbert (1965) [Science Fiction] — 4.8/5 (read)
Neuromancer by William Gibson (1984) [Cyberpunk] — 0.0/5 (to-read)
```

### 3. Edit this README

Fill in your name, what you're tracking, and a short description at the top of this file.

---

## Git Workflow

This is the sequence of commands you'll use every time you make a change. Get comfortable with it — you'll repeat it throughout the project.

### First time only — clone the repo

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### The commit cycle

```bash
# 1. Check what's changed
git status

# 2. Stage the files you want to commit
git add book.py main.py

# 3. Commit with a clear message describing what you did
git commit -m "Add genre, rating and status attributes to Book class"

# 4. Push to GitHub
git push

# 5. (Optional) Check your history
git log --oneline
```

---

## Session 1 Checklist

Before you finish, make sure you can tick all of these (You can edit and put an "X" between the brackets to tick):

- [ ] Repo cloned and opens in your editor
- [ ] `book.py` — `Book` class has all 6 attributes with correct defaults
- [ ] `book.py` — `__str__` returns a formatted string with all fields
- [ ] `main.py` — creates at least 3 books with varied data
- [ ] `main.py` — prints all books and output looks correct
- [ ] `README.md` — your name and library scope filled in
- [ ] At least 2 meaningful commits pushed to GitHub
- [ ] `git log --oneline` shows your commit history

---

## Features

*(You will update this section as the project grows)*
