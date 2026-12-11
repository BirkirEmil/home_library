# models
from models.book import Book
from models.exceptions import NotFoundError
# data
from data.Helper import Helpers


class BookData:
    """Saves book information to book file and retrieves information and returns to logic layer"""

    def __init__(self) -> None:
        self.helpers = Helpers()
        self.fileName = "bookData.json"

    def loadBooks(self) -> list[Book]:
        """Reads and returns information about all books."""
        bookList: list[None] = []
        books = self.helpers._readFile(self.fileName)
        for book in books:
            book: Book = Book(
                    bookID=book["ID"],
                    bookTitle=book["Title"],
                    bookYear=book["Year"],
                    bookISBN=str(book["ISBN"]),
                    bookCategory=book["Category"],
                    bookAuthor=book["Author"],
                    Copies=book["Copies"]
                )
            bookList.append(book)
        return bookList

    def saveNewBook(self, book) -> Book:
        """Saves the information about a new branch into a file."""
        existingBooks = self.helpers._readFile(self.fileName)

        existingBooks.append({
            "Title": book.bookTitle,
            "ID": int(book.bookID),
            "ISBN": int(book.bookISBN),
            "Category": book.bookCategory,
            "Author": book.bookAuthor,
            "AuthorID": int(book.authorID),
            "Year": int(book.bookYear),
            "Copies": []
        })

        self.helpers._writeFile(self.fileName, existingBooks)
        return book

    def updateBook(self, newBookInfo: Book) -> Book:
        """Updates a specific book with new information"""
        books = self.helpers._readFile(self.fileName)

        for book in books:
            if book["ID"] == int(newBookInfo.bookID):
                book["Title"] = newBookInfo.bookTitle
                book["ISBN"] = int(newBookInfo.bookISBN)
                book["Author"] = newBookInfo.bookAuthor
                book["Category"] = newBookInfo.bookCategory
                book["Year"] = int(newBookInfo.bookYear)
                break
        else:
            raise NotFoundError("ID does not exist, please try again")

        self.helpers._writeFile(self.fileName, books)
        return newBookInfo