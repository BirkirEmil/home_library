from models.physicalCopy import PhysicalCopy
from data.DataWrapper import DataWrapper
from logic.BookLogic2 import BookLogic


class PhysicalCopyLogic:
    """Sorts and edits physical copy data and sends to the data layer for saving and the UI layer to display"""

    def __init__(self, dataWrapper: DataWrapper, bookLogic2: BookLogic) -> None:
        self.dataWrapper = dataWrapper
        self.bookLogic2 = bookLogic2
        self.physicalCopy = PhysicalCopyLogic
        
    def registerCopy(self, bookID: int, branchID: int) -> PhysicalCopy:
        """Registers and returns a new copy of a book at the given branch."""
        bookID = int(bookID)
        branchID = int(branchID)
        allCopies = self.dataWrapper.loadCopies()
        book = self.bookLogic2.infoBook(bookID)
        copyTitle = book.bookTitle
        copy = PhysicalCopy(
            bookID= bookID,
            branchID= branchID,
            copyID= len(allCopies) + 1,
            copyStatus= "available",
            copyTitle= copyTitle,
        )
        return self.dataWrapper.saveCopy(copy)

    def listBookCopies(self, bookID: int) -> list[PhysicalCopy]:
        """Returns all physical copies of the book with the given ID."""
        bookID = int(bookID)
        allCopies = self.dataWrapper.loadCopies()
        bookCopies = []
        for copy in allCopies:
            if int(copy.bookID) == bookID:
                bookCopies.append(copy)
        return bookCopies