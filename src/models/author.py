class Author:
    """The writer/s of the books in our system"""
    def __init__(
        self,
<<<<<<< HEAD
        authorName: str,
        authorID: str, 
        authorYear: int
        ) -> None:
=======
        authorName: str, 
        authorYear: int,
        authorID: int | None = None,
    ) -> None:
>>>>>>> origin/main
        self.authorName = authorName
        self.authorYear = authorYear
        self.authorID = authorID