
# Books Inventory Manager

## Project Description

Books Inventory Manager is a Python command-line
application for managing an online bookstore.

## Features

- List all books
- Get book by ID
- Search books by title
- Add new books
- Calculate price statistics
- Group books by genre
- Find unique genres
- Save books to JSON
- Load books from JSON
- Handle invalid inputs and exceptions

## Technologies Used

- Python 3.10+
- uv
- tabulate
- mypy
- JSON

## Project Structure

```text
books-inventory/
├── main.py
├── inventory/
│   ├── __init__.py
│   ├── data.py
│   ├── services.py
│   ├── errors.py
│   └── storage.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation

```bash
uv sync
```

## Run the Application

```bash
uv run python main.py
```

## Type Checking

```bash
uv run mypy .
```

Expected result:

Success: no issues found in 5 source files

## Data Storage

Books are stored in books.json.

## Error Handling

The application handles invalid input,
missing books, duplicate books and invalid prices.
