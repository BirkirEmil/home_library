class Author:
    """The writer/s of the books in our system"""
    def __init__(
        self,
        authorName: str,
        authorID: str,
        authorYear: int
        ) -> None: # don't think it should return none because an initialized class is not empty
        self.authorName = authorName
        self.authorID = authorID
        self.authorYear = authorYear