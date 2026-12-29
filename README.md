# Library Management System

A beginner-friendly, console-based Library Management System built with Python 3.
It follows the supplied Product Requirements Document (PRD): plain Python,
object-oriented classes, in-memory lists, and JSON file persistence.

## Features

- List all books and show whether each is available or borrowed.
- Search books by title or ISBN.
- Borrow an available book.
- Return a borrowed book.
- View a member's active borrowing history.
- Identify overdue books.
- Validate user input and handle JSON/file errors.
- Save changes to `src/data.json` after every borrow or return.

## Project structure

```text
library_management_system/
|
|-- src/
|   |-- main.py
|   |-- book.py
|   |-- member.py
|   |-- loan.py
|   |-- data.json
|
|-- README.md
```

## Requirements

- Python 3.x
- No external packages are required.

## Run the project

Open a terminal in the project root and run:

```bash
python src/main.py
```

On Windows, you can also run:

```powershell
py src/main.py
```

## First run

The included `data.json` contains three sample books and one demo member so
the program can be tried immediately.

Demo member:
- Name: Demo Member
- Email: member@example.com

You can borrow a sample book using its ISBN shown in the List books option.
When borrowing, enter a due date in `YYYY-MM-DD` format. A new member is
created automatically when an email is not already registered.

## Data storage

All records are stored locally in `src/data.json`. The file contains three
top-level lists: `books`, `members`, and `loans`. Do not delete this file if
you want to retain your library data.

## Design notes

- `Book`, `Member`, and `Loan` are separate classes.
- `Library` manages the collections and application operations.
- Books, members, and loans are held in Python lists while the program runs.
- JSON is loaded when the application starts and saved after each change.
- The application is intended for one local user. It has no web interface,
  payment gateway, or multi-user permission system.
