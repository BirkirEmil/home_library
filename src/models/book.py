class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookID: str,
        bookName: str,
        bookISBN: str,
        bookAuthor: authorID,
        bookCategory: categoryID,
        bookYear: int
        ) -> None: # don't think it should return none because an initialized class is not empty
        self.bookID = bookID
        self.bookName = bookName
        self.bookISBN = bookISBN
        self.bookAuthor = bookAuthor #vantar authorID
        self.bookCategory = bookCategory #vantar categoryID
        self.bookYear = bookYear
