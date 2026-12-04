import json
from models.book import Book

class BookData:
    def __init__(self):
        pass
    
    def saveBook(self, book):
        """Assign a book ID and save the new book to the JSON file."""
        books = self.loadBooks()

        highestNumber = 0
        for savedBook in books:
            number = savedBook.bookNumber
            if number is None:
                number = savedBook.bookID

            if number is not None and number > highestNumber:
                highestNumber = number

        book.bookNumber = highestNumber + 1
                
        book.bookID = int(f"{book.bookNumber}{book.authorID}{book.categoryID}")

        for savedBook in books:
            if savedBook.bookID == book.bookID:
                raise ValueError("This Book ID already exists.")
            
        books.append(book)

        booksToSave = []
        for savedBook in books:
            bookInfo = {
                "bookID": savedBook.bookID,
                "bookNumber": savedBook.bookNumber,
                "categoryID": savedBook.categoryID,
                "bookName": savedBook.bookName,
                "bookYear": savedBook.bookYear,
                "bookAuthor": savedBook.bookAuthor,
                "bookISBN": savedBook.bookISBN,
                "bookCategory": savedBook.bookCategory,
                "bookSubCategory": savedBook.bookSubCategory,
                "authorID": savedBook.authorID
            }
            booksToSave.append(bookInfo)

        with open("data_files/books.json", "w", encoding="utf-8") as file:
            json.dump(booksToSave, file)

        return book


    def loadBooks(self):
        """Load all books from JSON file and returning them as a list."""
        try:
            with open("data_files/books.json", encoding="utf-8") as file:
                savedBooks = json.load(file)
        except FileNotFoundError:
            return []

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

        with open("data_files/books.json", "w", encoding="utf-8") as file:
            json.dump(booksToSave, file)

        return True




