from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError
from data.DataWrapper import DataWrapper
from logic.BookLogic2 import BookLogic

class PhysicalCopyLogic:
    def __init__(self, dataWrapper: DataWrapper, bookLogic2: BookLogic):#"physicalCopy: PhysicalCopy):
        self.dataWrapper = dataWrapper
        self.bookLogic2 = bookLogic2
        #self.physicalCopy = physicalCopy
        


    def registerCopy(self, bookID: int, branchID: int) -> PhysicalCopy:
        bookID = int(bookID)
        branchID = int(branchID)
        allCopies = self.dataWrapper.loadCopies()
        book = self.bookLogic2.infoBook(bookID)
        copyTitle = book.bookTitle
        copy = PhysicalCopy(
            bookID= bookID,
            branchID= branchID,
            copyID= len(allCopies) + 1,
            copyStatus= self.physicalCopy.AVAILABLE,
            copyTitle= copyTitle,
        )
        return self.dataWrapper.saveCopy(copy)

    def listBookCopies(self, bookID: int) -> list[PhysicalCopy]:
        bookID = int(bookID)
        allCopies = self.dataWrapper.loadCopies()
        bookCopies = []
        for copy in allCopies:
            if copy.bookID == bookID:
                bookCopies.append(copy)
        return bookCopies
        
