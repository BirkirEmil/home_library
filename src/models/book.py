from models.author import Author
class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookName: str,
        bookYear: int,
        bookAuthor: int, #auhtorID
        bookISBN: str, 
        bookCategory: str, #categoryName
        bookSubCategory: str = None,
        bookID: int | None = None
    ) -> None:
        self.bookName = bookName
        self.bookYear = bookYear
        self.bookAuthor = bookAuthor #authorID
        self.bookISBN = bookISBN
        self.bookCategory = bookCategory #categoryName
        self.bookSubCategory = bookSubCategory
        self.bookISBN = bookISBN
        self.bookID = bookID
