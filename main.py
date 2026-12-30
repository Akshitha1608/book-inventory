
from tabulate import tabulate

from inventory.data import BOOKS
from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre,
)
from inventory.storage import save_books, load_books
from inventory.errors import (
    InventoryError,
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError,
)


def display_books(books: list[dict]) -> None:
    """Display books in a table."""
    if not books:
        print("No books found.")
        return

    print(tabulate(books, headers="keys", tablefmt="grid"))


def main() -> None:
    """Run the Books Inventory Manager."""
    try:
        books = load_books()

        while True:
            print("\n=== Books Inventory ===")
            print("1. List books")
            print("2. Get book by id")
            print("3. Search by title")
            print("4. Add a book")
            print("5. Price stats")
            print("6. Group by genre")
            print("7. Save to file")
            print("8. Exit")

            choice = input("Choose an option: ").strip()

            try:
                if choice == "1":
                    result = list_books(books)
                    display_books(result)

                elif choice == "2":
                    book_id = int(input("Enter book id: "))
                    book = get_book(books, book_id)
                    display_books([book])

                elif choice == "3":
                    query = input("Enter title to search: ")
                    result = search_books(books, query)
                    display_books(result)

                elif choice == "4":
                    title = input("Title: ")
                    author = input("Author: ")
                    genre = input("Genre: ")
                    price = float(input("Price: "))

                    year_text = input("Year (press Enter to skip): ").strip()
                    year = int(year_text) if year_text else None

                    add_book(
                        books,
                        title=title,
                        author=author,
                        genre=genre,
                        price=price,
                        year=year,
                    )
                    print("Book added successfully.")

                elif choice == "5":
                    minimum, maximum, average = price_stats(books)
                    stats = [
                        ["Minimum price", minimum],
                        ["Maximum price", maximum],
                        ["Average price", round(average, 2)],
                    ]
                    print(tabulate(stats, headers=["Statistic", "Value"], tablefmt="grid"))

                elif choice == "6":
                    groups = group_by_genre(books)
                    for genre, titles in groups.items():
                        print(f"\n{genre}:")
                        for title in titles:
                            print(f" - {title}")

                elif choice == "7":
                    save_books(books)
                    print("Books saved successfully.")

                elif choice == "8":
                    print("Session ended.")
                    break

                else:
                    print("Please choose a number from 1 to 8.")

            except ValueError:
                print("Please enter a valid number.")

            except BookNotFoundError as e:
                print(f"Error: {e}")

            except DuplicateBookError as e:
                print(f"Error: {e}")

            except InvalidPriceError as e:
                print(f"Error: {e}")

            except InventoryError as e:
                print(f"Error: {e}")

            except Exception as e:
                print("Something went wrong.")
                print(e)

    finally:
        print("Session ended.")


if __name__ == "__main__":
    main()
