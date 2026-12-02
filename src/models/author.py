class Author:
    """The writer/s of the books in our system"""
    def __init__(
        self,
        authorName: str, 
        authorYear: int,
        authorID: int | None = None,
    ) -> None:
        self.authorName = authorName
        self.authorYear = authorYear
        self.authorID = authorID