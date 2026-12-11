from models.physicalCopy import PhysicalCopy
import json
from models.exceptions import NotFoundError
from data.Helper import Helpers

class PhysicalCopyData:

    copyCache: list = None

    def __init__(self) -> None:
        self.helpers = Helpers()
        self.fileName = "copies.json"

    def saveCopy(self, copy: PhysicalCopyCopy) -> PhysicalCopyCopy:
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
    

    # def _readFile(self) -> list:
    #     if self.copyCache != None:
    #         return self.copyCache
    #     with open("../dataFiles/copies.json", "r", newline="", encoding="utf-8")as file:
    #         copyDataJSON = json.load(file)
    #     self.copyCache = copyDataJSON
    #     return copyDataJSON


    # def _writeFile(self, saved):
    #     with open("../dataFiles/copies.json", "w", encoding="utf-8") as file:
    #         json.dump(saved, file, indent=4, ensure_ascii=False)
    #     self.copyCache = saved

    def _toDict(self, copy: PhysicalCopy) -> dict:
        return {
            "bookID": copy.bookID,
            "branchID": copy.branchID,
            "copyID": copy.copyID,
            "copyTitle": copy.copyTitle,
            "copyStatus": copy.copyStatus,
        }
    def _fromDict(self, copy: dict) -> PhysicalCopy:
        status = PhysicalCopy.AVAILABLE
        return PhysicalCopy(
            bookID= copy["bookID"],
            branchID= copy["branchID"],
            copyID= copy["copyID"],
            copyTitle= copy["copyTitle"],
            copyStatus= status,
        )