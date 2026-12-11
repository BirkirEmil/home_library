from models.book import Book
from models.author import Author
from models.physicalCopy import PhysicalCopy

from models.exceptions import NotFoundError, AlreadyExistsError


class BookLogic:
    def __init__(self, dataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def listBooks(self) -> list[Book]:
        """Gets and returns information about all books.
        Does not need to touch the information being passed along.
        """
        return self.dataWrapper.listBooks()

    def infoBook(self, bookID: int) -> Book:
        """Gets a list with information about all books.
        Goes through the list of books, finds the right one and returns it.
        """
        books: list[Book] = self.dataWrapper.listBooks()

        for book in books:
            if book.bookID == int(bookID):
                return book

        raise NotFoundError("ID does not exist, please try again")

    def listBookCopies(self, bookID: str) -> list[PhysicalCopy]:
        """Gets information about all copies from all books.
        Returns all copies from specific book.
        """
        all_copies: list[PhysicalCopy] = self.dataWrapper.listBookCopies()
        copyList: list[PhysicalCopy] = []

        for copy in all_copies:
            if copy.copyLoc == bookID:
                copyList.append(copy)

        return copyList

    def registerBook(self, newBook: Book) -> Book:
        """Checks, sends and returns a new book.

        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation"""

        existingAuthors: list[Author] = self.dataWrapper.listAuthors()
        for author in existingAuthors:
            if newBook.bookAuthor == author.authorName:
                newBook.authorID = author.authorID
        if newBook.authorID is None:
            newBook.authorID = str(max((int(branch.authorID) for branch in existingAuthors), default=0) + 1)
            newAuthor: Author = Author(authorID = newBook.authorID,
                                    authorName = newBook.bookAuthor)
            self.dataWrapper.registerAuthor(newAuthor)
        existingBooks: list[Book] = self.dataWrapper.listBooks()
        for book in existingBooks:
            if newBook.bookTitle == book.bookTitle:
                raise AlreadyExistsError("This book is already in the system")
        newBook.bookID = str(max((int(branch.bookID) for branch in existingBooks), default=0) + 1)
        return self.dataWrapper.registerBook(newBook)

    def editBook(self, newBookInfo: Book) -> Book:
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.editBook(newBookInfo)
