from models.book import Book


class BookLogic:
    def __init__(self, dataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerBook(self, book: Book) -> Book:
        """Registers a new book and returns the saved book."""
        return self.dataWrapper.registerBook(book)

    def listBooks(self) -> list[Book]:
        """Returns all registered books."""
        return self.dataWrapper.listBooks()

    def infoBook(self, bookID: int) -> Book | None:
        """Returns the book with the given ID, or None if none is found."""
        return self.dataWrapper.infoBook(bookID)

    def editBook(self, book: Book) -> bool:
        """Updates an existing book and returns whether the update succeeded."""
        return self.dataWrapper.editBook(book)