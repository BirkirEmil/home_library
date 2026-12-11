# models
from models.book import Book
from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError
# data
from data.Helper import Helpers

class BookData:
    def __init__(self) -> None:
        self.helpers = Helpers()
        self.fileName = "bookData.json"


    def loadBooks(self) -> list[Book]: #listbooks, infoBook, listBookCopies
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

    # def loadCopiesInBranch(self) -> list[PhysicalCopy]:
    #     """Reads and returns information about all copies in all branches."""
    #     copyList: list[PhysicalCopy] = []
    #     copiesInAllBranches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)
    #     for branchIdentifier, branch in copiesInAllBranches.items():
    #         for book in branch["Books"]:
    #             copy: PhysicalCopy = PhysicalCopy(
    #                             copyID = book["copyID"],
    #                             copyTitle = book["Title"],
    #                             copyStatus = "Available", #branchCopies["Status"]?
    #                         # not needed for the copies, needed for the model
    #                             copyOfBookID = book["copyID"],
    #                             copyLoc = branchIdentifier
    #                             )
    #             copyList.append(copy)
    #     return copyList


    # def loadCopiesOfBook(self, bookID): # wtf is this doing here? needs docstring and type hints
    #     branches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)
    #     copies = []

    #     for branchID, branch in branches.items():
    #         for book in branch["Books"]:
    #             if book["bookID"] == bookID: # LOGIC LAYER
    #                 copy = PhysicalCopy(
    #                     copyOfBookID=bookID,
    #                     copyLoc=int(branchID),
    #                     copyID=book["copyID"],
    #                     copyTitle=book["Title"],
    #                 )
    #                 copies.append(copy)

    #     return copies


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
