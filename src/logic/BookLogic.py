class BookLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerBook(self, book):
        savedBook = self.dataWrapper.registerBook(book)
        return savedBook

    def listBooks(self, book):
        books = self.dataWrapper.listBooks(book)
        return books

    def infoBook(self, bookID):
        return self.dataWrapper.infoBook(bookID)

    def editBook(self, book):
        return self.dataWrapper.editBook(book)