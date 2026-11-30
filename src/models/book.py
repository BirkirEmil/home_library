class Book:
    def __init__(self, bookID, bookName, bookISBN, bookAuthor, bookCategory, bookYear) -> None:
        self.bookID = bookID
        self.bookName = bookName
        self.bookISBN = bookISBN
        self.bookAuthor = bookAuthor #vantar authorID
        self.bookCategory = bookCategory #vantar categoryID
        self.bookYear = bookYear
