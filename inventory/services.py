
from typing import Any

Book = dict[str, Any]
Books = list[Book]


def list_books(
    books: Books,
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5,
) -> Books:
    """Return a list of books."""
    filtered = [
        book for book in books
        if (genre is None or book["genre"].lower() == genre.lower())
        and (not in_stock_only or book["in_stock"])
    ]
    return filtered[max(0, skip):max(0, skip) + max(0, limit)]


def get_book(books: Books, book_id: int) -> Book:
    """Find a book by its ID."""
    for book in books:
        if book["id"] == book_id:
            return book
    raise ValueError(f"Book with ID {book_id} not found")


def search_books(books: Books, query: str) -> Books:
    """Search books by title."""
    if len(query.strip()) < 2:
        raise ValueError("Search query must have at least 2 characters")

    return [
        book for book in books
        if query.lower() in book["title"].lower()
    ]


def add_book(
    books: Books,
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None,
) -> Book:
    """Add a new book to the inventory."""
    if price <= 0:
        raise ValueError("Price must be greater than zero")

    for book in books:
        if (
            book["title"].lower() == title.lower()
            and book["author"].lower() == author.lower()
        ):
            raise ValueError("This book already exists")

    new_id = max((book["id"] for book in books), default=0) + 1

    new_book: Book = {
        "id": new_id,
        "title": title,
        "author": author,
        "genre": genre,
        "price": price,
        "year": year,
        "tags": tags.copy() if tags else [],
        "in_stock": True,
        "discount": None,
    }

    books.append(new_book)
    return new_book


def final_price(price: float, discount: float | None = None) -> float:
    """Calculate the final price after discount."""
    if price <= 0:
        raise ValueError("Price must be greater than zero")

    if discount is None:
        return price

    if not 0 <= discount <= 100:
        raise ValueError("Discount must be between 0 and 100")

    return price * (1 - discount / 100)


def price_stats(books: Books) -> tuple[float, float, float]:
    """Calculate minimum, maximum and average prices."""
    if not books:
        return (0.0, 0.0, 0.0)

    prices = [float(book["price"]) for book in books]

    return (min(prices), max(prices), sum(prices) / len(prices))


def group_by_genre(books: Books) -> dict[str, list[str]]:
    """Group book titles by genre."""
    groups: dict[str, list[str]] = {}

    for book in books:
        genre = book["genre"]
        groups.setdefault(genre, []).append(book["title"])

    return groups


def unique_genres(books: Books) -> set[str]:
    """Return all unique genres."""
    return {book["genre"] for book in books}

