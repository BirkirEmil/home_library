from src.models.author import Author
class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookName: str,
        bookYear: int,
        bookAuthor: int, #authorID
        bookCategory: str, #categoryName
        bookSubCategory: str = None,
        bookISBN: str = None,
        bookID: int | None = None
    ) -> None:
        self.bookName = bookName
        self.bookYear = bookYear
        self.bookAuthor = bookAuthor #authorID
        self.bookCategory = bookCategory #categoryName
        self.bookSubCategory = bookSubCategory
        self.bookISBN = bookISBN
        self.bookAuthor = bookAuthor #vantar authorID
        self.bookCategory = bookCategory #vantar categoryID
        self.bookYear = bookYear