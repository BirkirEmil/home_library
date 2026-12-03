import json
from models.book import Book

class BookData:
    def __init__(self):
        pass
    
    def saveBook(self, book):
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
    def loadBookInfo(self):
        pass
    def updateBook(self):
        pass