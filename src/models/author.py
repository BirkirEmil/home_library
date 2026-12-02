class Author:
    """The writer/s of the books in our system"""
    def __init__(
        self,
        authorName: str, 
        authorYear: int,
        authorID: str = None,
        ) -> None:
        self.authorName = authorName
        self.authorID = authorID
        self.authorYear = authorYear