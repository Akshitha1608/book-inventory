

import json
from typing import Any

from inventory.data import BOOKS
from inventory.errors import InventoryError

Book = dict[str, Any]
Books = list[Book]


def save_books(
    books: Books,
    path: str = "books.json",
) -> None:
    """Save books to a JSON file."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(books, file, indent=4)

    except OSError as e:
        raise InventoryError("Could not save books") from e

    else:
        print("Books saved successfully.")

    finally:
        print("Storage operation finished.")


def load_books(path: str = "books.json") -> Books:
    """Load books from a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        return [book.copy() for book in BOOKS]

    except json.JSONDecodeError as e:
        raise InventoryError("books.json is corrupted") from e

    except OSError as e:
        raise InventoryError("Could not load books") from e

    else:
        if not isinstance(data, list):
            raise InventoryError("books.json is corrupted")

        return data

    finally:
        print("Storage operation finished.")
