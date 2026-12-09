from models.exceptions import NotFoundError
from models.branch import Branch
from models.physicalCopy import PhysicalCopy

from data.Helper import Helpers

class BranchData:
        
    def __init__(self):
        self.helpers = Helpers()
        self.fileName = "branchData.json"


    def loadBranches(self):
        """Reads and returns information about all branches"""
        
        branchList = []
        branches = self.helpers._readFile(self.fileName)

        for branchID, branchInfo in branches.items():
            branch = Branch(
                    branchID = branchID,
                    branchName = branchInfo["Name"],
                    branchAddress = branchInfo["Address"],
                    branchZip = branchInfo["Zip"],
                )
            branchList.append(branch)
        return branchList 


    def loadBranchInfo(self, branchID):
        """Reads and returns information about a specific branch"""
        
        branchInfo = self.helpers._readFile(self.fileName)
        for branchIdentifier, branch in branchInfo.items():
            if branchIdentifier == branchID:
                branch = Branch(
                    branchID = branchIdentifier,
                    branchName = branch["Name"],
                    branchAddress = branch["Address"],
                    branchZip = branch["Zip"],
                )
                return branch
        else:
            raise NotFoundError("ID does not exist, please try again")


    def loadCopiesInBranch(self, branchID):
        """Reads and returns information about all copies in a specific branch"""
        branchID = branchID
        copyList = []
        copiesInAllBranches = self.helpers._readFile(self.fileName)
        
        for branchIdentifier, branch in copiesInAllBranches.items():
            if branchIdentifier == branchID:
                for book in branch["Books"]:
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

    def loadCopiesOfBook(self, bookID):
        branches = self.helpers._readFile(self.fileName)
        copies = []

        for branchID, branch in branches.items():
            for book in branch["Books"]:
                if book["bookID"] == bookID:
                    copy = PhysicalCopy(
                        copyOfBookID=bookID,
                        copyLoc=int(branchID),
                        copyID=book["copyID"],
                        copyTitle=book["Title"],
                    )
                    copies.append(copy)

        return copies


    def saveNewBranch(self, branch):
        """Saves the information about a new branch into a file"""
        existingBranches = self.helpers._readFile(self.fileName)

        branch.branchID = max((int(i) for i in existingBranches), default=0) + 1
        existingBranches[str(branch.branchID)] = {
                                                "Name": branch.branchName,
                                                "Address": branch.branchAddress,
                                                "Zip": int(branch.branchZip),
                                                "Books": []
                                                }
        self.helpers._writeFile(self.fileName, existingBranches)
        return branch


    def updateBranch(self, newBranchInfo):
        """Updates a specific branch with new information""" 
        branches = self.helpers._readFile(self.fileName)

        for branchIdentifier, branch in branches.items():
            if branchIdentifier == str(newBranchInfo.branchID):
                
                branch["Name"] = newBranchInfo.branchName
                branch["Address"] = newBranchInfo.branchAddress
                branch["Zip"] = int(newBranchInfo.branchZip)
                
                self.helpers._writeFile(self.fileName, branches)
                return newBranchInfo