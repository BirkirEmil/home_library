import json
from models.book import Book

class BookData:
    def __init__(self):
        pass
    
    def saveBook(self, book):
        books = self.loadBooks()

        highestID = 0
        for savedBook in books:
            if savedBook.bookID > highestID:
                highestID = savedBook.bookID

        book.bookID = highestID + 1
        books.append(book)

        booksToSave = []
        for savedBook in books:
            bookInfo = {
                "bookID": savedBook.bookID,
                "bookName": savedBook.bookName,
                "bookYear": savedBook.bookYear,
                "bookAuthor": savedBook.bookAuthor,
                "bookISBN": savedBook.bookISBN,
                "bookCategory": savedBook.bookCategory,
                "bookSubCategory": savedBook.bookSubCategory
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