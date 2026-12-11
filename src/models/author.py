class Author:
    """The writers of the books in our system"""
    
    def __init__(
        self,
        authorName: str, 
        authorID: int | None = None,
        books: list | None = None,
        authorYear: int | None = None,
    ) -> None:
        self.authorName = authorName
        self.authorID = authorID
        self.books = books
        self.authorYear = authorYear
