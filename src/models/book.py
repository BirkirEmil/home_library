class Book:
    """The data representing a particular work in our system"""
    
    def __init__(
        self,
        bookTitle: str,
        bookYear: int,
        bookISBN: str,
        bookCategory: str | list,
        bookAuthor: str,
        AuthorID: int | None = None,
        bookID: int | None = None,
        Copies: list[int] = []
    ) -> None:
        self.bookTitle = bookTitle
        self.bookYear = bookYear
        self.bookISBN = bookISBN
        self.bookCategory = bookCategory #categoryName
        self.bookAuthor = bookAuthor
        self.authorID = AuthorID
        self.bookID = bookID
        self.copies = Copies



