from src.models.author import Author
class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookName: str,
        bookAuthor: str, #authorID
        bookCategory: str, #categoryID
        bookYear: str,
        bookISBN: str = None,
        bookID: str = None
        ) -> None:
        self.bookID = bookID
        self.bookName = bookName
        self.bookISBN = bookISBN
        self.bookAuthor = bookAuthor #vantar authorID
        self.bookCategory = bookCategory #vantar categoryID
        self.bookYear = bookYear