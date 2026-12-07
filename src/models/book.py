class Book:
    """The data representing a particular work in our system"""
    def __init__(
        self,
        bookName: str,
        bookYear: int,
        bookISBN: str, 
        bookCategory: str, #categoryName
        bookAuthor: str,
        bookID: int | None = None,
        reservations : list | None = None
        #bookData.json er með author name, bæta við authorID?    
    ) -> None:
        self.bookName = bookName
        self.bookYear = bookYear
        self.bookISBN = bookISBN
        self.bookCategory = bookCategory #categoryName
        self.bookAuthor = bookAuthor
        self.bookID = bookID
        self.reservations = reservations


