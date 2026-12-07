from models.exceptions import NotFoundError
from models.branch import Branch
from models.physicalCopy import PhysicalCopy
import json

class BranchData:
        
    def __init__(self):
        self.branch = Branch


    def _readFile(self) -> dict:
        try:
            with open("jsonData/branchData.json", "r", newline="", encoding="utf-8")as read_file:
                branchDataJSON = json.load(read_file)
            return branchDataJSON
        except FileNotFoundError:
            raise FileNotFoundError("Json file is missing")


    def _writeFile(self, writeData: dict) -> None:
        with open("jsonData/branchData.json", "w", newline="", encoding="utf-8")as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)


    def saveNewBranch(self,branch):
        """Saves the information about a new branch into a file"""
        existingBranches = self._readFile()

        newBranchID = 0
        for branchName in existingBranches.items():
            newBranchID += 1
        branch.branchID = newBranchID + 1
        existingBranches[branch.branchID] = {
            "name": branch.branchName,
            "address": branch.branchAddress,
            "zip": int(branch.branchZip),
            "books": []
        }
        self._writeFile(existingBranches)
        return branch


    def loadBranches(self):
        """Reads and returns information about all branches"""
        
        branchList = []
        branches = self._readFile()

        for branchID, branchInfo in branches.items():
            branch = Branch(
                    branchID = branchID,
                    branchName = branchInfo["name"],
                    branchAddress = branchInfo["address"],
                    branchZip = branchInfo["zip"],
                )
            branchList.append(branch)
        return branchList 


    def loadBranchInfo(self, branchID):
        """Reads and returns information about a specific branch"""
        
        branchInfo = self._readFile()
        for branchIdentifier, branch in branchInfo.items():
            if branchIdentifier == branchID:
                branch = Branch(
                    branchID = branchIdentifier,
                    branchName = branch["name"],
                    branchAddress = branch["address"],
                    branchZip = branch["zip"],
                )
                return branch
        else:
            raise NotFoundError("ID does not exist, please try again")


    def updateBranch(self, newBranchInfo):
        """Updates a specific branch with new information""" 
        branches = self._readFile()

        for branchIdentifier, branch in branches.items():
            if branchIdentifier == str(newBranchInfo.branchID):
                
                branch["name"] = newBranchInfo.branchName
                branch["address"] = newBranchInfo.branchAddress
                branch["zip"] = int(newBranchInfo.branchZip)
                
                self._writeFile(branches)
                return newBranchInfo


    def loadCopiesInBranch(self, branchID):
        """Reads and returns information about all copies in a specific branch"""
        branchID = branchID
        copyList = []
        copiesInAllBranches = self._readFile()
        
        for branchIdentifier, branch in copiesInAllBranches.items():
            if branchIdentifier == branchID:
                for book in branch["books"]:
                    copy = PhysicalCopy(
                        copyID = book["copyID"],
                        copyTitle = book["Title"],
                        copyStatus = "Available", #branchCopies["Status"]?
                        
                        # not needed for the copies but needed for the model
                        copyOfBookID = book["copyID"],
                        copyLoc = book["copyID"]
                    )
                    copyList.append(copy)
                return copyList