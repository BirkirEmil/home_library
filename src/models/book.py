class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookName: str,
        bookYear: int,
        bookISBN: str, 
        bookCategory: str | list,
        bookAuthor: str,
        authorID: int | None = None,
        bookID: int | None = None
    ) -> None:
        self.bookName = bookName
        self.bookYear = bookYear
        self.bookISBN = bookISBN
        self.bookCategory = bookCategory #categoryName
        self.bookAuthor = bookAuthor
        self.authorID = authorID
        self.bookID = bookID



