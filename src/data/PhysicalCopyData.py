from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError
from data.Helper import Helpers

class PhysicalCopyData:
    """Saves physical copy information to physical copy file and retrieves information and returns to logic layer"""

    copyCache: list = None

    def __init__(self) -> None:
        self.helpers = Helpers()
        self.fileName = "copies.json"

    def saveCopy(self, copy: PhysicalCopy) -> PhysicalCopy:
        """Adds a new physical copy to the end of the file"""
        saved = self.helpers._readFile(self.fileName)
        saved.append(self._toDict(copy))
        self.helpers._writeFile(self.fileName, saved)
        return copy
        
    def updateCopy(self, physicalCopy: PhysicalCopy) -> PhysicalCopy:
        """Updeates new information about copy info"""
        saved = self.helpers._readFile(self.fileName)
        for i in range(len(saved)):
            copy = saved[i]
            if copy["copyID"] == physicalCopy.copyID:
                copy = self._toDict(physicalCopy)
                self.helpers._writeFile(self.fileName, copy)
                return physicalCopy
            
        raise NotFoundError("Physical copy not found")
    
    def loadCopies(self) -> list[PhysicalCopy]:
        """Gets all physical copies"""
        result = []
        for c in self.helpers._readFile(self.fileName):
            copy = self._fromDict(c)
            result.append(copy)
        return result

    def _toDict(self, copy: PhysicalCopy) -> dict:
        """Converts incoming model into a dictionary"""
        return {
            "bookID": copy.bookID,
            "branchID": copy.branchID,
            "copyID": copy.copyID,
            "copyTitle": copy.copyTitle,
            "copyStatus": copy.copyStatus,
        }
    
    def _fromDict(self, copy: dict) -> PhysicalCopy:
        """Converts incoming data into model class"""
        status = PhysicalCopy.AVAILABLE
        return PhysicalCopy(
            bookID= copy["bookID"],
            branchID= copy["branchID"],
            copyID= copy["copyID"],
            copyTitle= copy["copyTitle"],
            copyStatus= status,
        )