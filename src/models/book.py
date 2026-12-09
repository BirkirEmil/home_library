class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        Title: str,
        Year: int,
        ISBN: str, 
        Category: str | list,
        Author: str,
        AuthorID: int | None = None,
        ID: int | None = None,
        Copies: list[int] = []
    ) -> None:
        self.bookName = Title
        self.bookYear = Year
        self.bookISBN = ISBN
        self.bookCategory = Category #categoryName
        self.bookAuthor = Author
        self.authorID = AuthorID
        self.bookID = ID
        self.copies = Copies



