from src.models.book import Book

class BookLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerBook(self, book):
        savedBook = self.dataWrapper.registerBook(book)
        return savedBook
    def listBooks(self):
        raise
    def infoBook(self):
        raise
    def editBook(self):
        raise

