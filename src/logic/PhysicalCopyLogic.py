from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError
from data.DataWrapper import DataWrapper
from logic.BookLogic2 import BookLogic

class PhysicalCopyLogic:
    def __init__(self, dataWrapper: DataWrapper, bookLogic2: BookLogic):
        self.dataWrapper = dataWrapper
        self.bookLogic2 = bookLogic2
        self.physicalCopy = PhysicalCopyLogic
        


    def registerCopy(self, bookID: str, branchID: str) -> PhysicalCopy:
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

    def listBookCopies(self, bookID: str) -> list[PhysicalCopy]:
        bookID = int(bookID)
        allCopies = self.dataWrapper.loadCopies()
        bookCopies = []
        for copy in allCopies:
            if int(copy.bookID) == bookID:
                bookCopies.append(copy)
        return bookCopies
        
