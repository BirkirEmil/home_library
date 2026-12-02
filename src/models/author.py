class Author:
    """The writer/s of the books in our system"""
    def __init__(
        self,
        authorName: str,
        authorID: str, 
        authorYear: int
        ) -> None:
        self.authorName = authorName
        self.authorID = authorID
        self.authorYear = authorYear