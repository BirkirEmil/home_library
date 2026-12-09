import json
from models.book import Book


class BookData:
    def __init__(self):
        pass

    
    def saveFile(self, data):
        bookData = "jsonData/bookData.json"

        with open(bookData, "r", encoding="utf-8") as bookFile:
            oldBooks = json.load(bookFile)

        oldBooksByID = {}
        for oldBook in oldBooks:
            oldID = oldBook.get("ID", oldBook.get("bookID"))
            oldBooksByID[oldID] = oldBook

        booksToSave = []
        for book in data:
            oldBook = oldBooksByID.get(book["bookID"], {})
            authorID = book.get("authorID")
            if authorID is None:
                authorID = oldBook.get("AuthorID", oldBook.get("authorID"))

            booksToSave.append({
                "Title": book["bookName"],
                "ID": book["bookID"],
                "ISBN": book["bookISBN"],
                "Category": book["bookCategory"],
                "Author": book["bookAuthor"],
                "AuthorID": authorID,
                "Year": book["bookYear"],
                "Copies": oldBook.get("Copies", []),
            })

        with open(bookData, "w", encoding="utf-8") as bookFile:
            json.dump(booksToSave, bookFile, ensure_ascii=False, indent=4)

    def saveBook(self, book):
        """Assign a book ID and save the new book to the JSON file."""
        books = self.loadBooks()

        highestID = 0
        for savedBook in books:
            if (
                savedBook.bookName.strip().lower() == book.bookName.strip().lower()
                and savedBook.bookAuthor.strip().lower() == book.bookAuthor.strip().lower()
                and savedBook.bookYear == book.bookYear
            ):
                raise ValueError("This book is already registered.")

            if savedBook.bookID is not None and savedBook.bookID > highestID:
                highestID = savedBook.bookID
        book.bookID = highestID + 1


        for savedBook in books:
            if savedBook.bookID == book.bookID:
                raise ValueError("This Book ID already exists.")

        books.append(book)

        booksToSave = []
        for savedBook in books:
            bookInfo = {
                "bookName": savedBook.bookName,
                "bookID": savedBook.bookID,
                "bookYear": savedBook.bookYear,
                "bookAuthor": savedBook.bookAuthor,
                "authorID": savedBook.authorID,
                "bookISBN": savedBook.bookISBN,
                "bookCategory": savedBook.bookCategory,
            }
            booksToSave.append(bookInfo)

        self.saveFile(booksToSave)

        return book

    def loadBooks(self):
        """Load all books from JSON file and returning them as a list."""
        try:
            with open("data_files/books.json", encoding="utf-8") as file:
                savedBooks = json.load(file)

        except FileNotFoundError:
            with open("jsonData/bookData.json", encoding="utf-8") as file:
                savedBooks = json.load(file)

                if savedBooks and "bookID" in savedBooks[0]:
                    return [Book(**entry) for entry in savedBooks]

            return [
                # Hér heldur núverandi Book(...) kóðinn áfram.
                Book(
                    bookID=entry["ID"],
                    bookName=entry["Title"],
                    bookYear=entry["Year"],
                    bookISBN=str(entry["ISBN"]),
                    bookCategory=entry["Category"],
                    bookAuthor=entry["Author"],
                    authorID=entry.get("AuthorID"),
                )
                for entry in savedBooks
            ]

        books = []
        for savedBook in savedBooks:
            book = Book(**savedBook)
            books.append(book)

        return books

    def loadBookInfo(self, bookID):
        """Find a saved book book by its ID."""
        for book in self.loadBooks():
            if book.bookID == bookID:
                return book
        return None

    def updateBook(self, book):
        """Save changes to an existing book."""
        books = self.loadBooks()
        booksToSave = []
        bookFound = False

        for savedBooks in books:
            if savedBooks.bookID == book.bookID:
                booksToSave.append(vars(book))
                bookFound = True
            else:
                booksToSave.append(vars(savedBooks))

        if not bookFound:
            return False

        self.saveFile(booksToSave)
        return True
