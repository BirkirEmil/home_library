class BookLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerBook(self, book):
        savedBook = self.dataWrapper.registerBook(book)
        return savedBook

    def listBooks(self):
        return self.dataWrapper.listBooks()

    def infoBook(self, bookID):
        return self.dataWrapper.infoBook(bookID)

    def editBook(self, book):
        return self.dataWrapper.editBook(book)
