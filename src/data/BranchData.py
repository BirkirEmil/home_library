from models.branch import Branch
from models.physicalCopy import PhysicalCopy

class BranchData:
    def __init__(self):
        self.branch = Branch


    def saveNewBranch(self,branch): # load info on branch from a json file
        """Saves the information about a new branch into a file"""
        newBranch = branch
        
        branchID: int = 2 # THIS IS A FUCKING DUMMY SHIT FUCK REPLACE FUCKING LATER PLEASE DONT FUCKING FORGET OR ILL CRY

        newBranch.branchID = branchID
        return branch


    def loadBranches(self): # load info on branch from a json file
        """Reads and returns information about all branches"""
        branchlist = []

        branch1 = Branch(branchName = "name1",
                    branchAddress = "address1",
                    branchZip = "zip1",
                    branchID = "1"
                    )
        branch2 = Branch(branchName = "name2",
                    branchAddress = "address2, hint: I work",
                    branchZip = "zip2",
                    branchID = "2"
                    )
        branch3 = Branch(branchName = "name3",
                    branchAddress = "address3",
                    branchZip = "zip3",
                    branchID = "3"
                    )
        
        branchlist.append(branch1)
        branchlist.append(branch2)
        branchlist.append(branch3)

        return branchlist 


    def loadBranchInfo(self, branchID): # load info on branch from a json file
        """Reads and returns information about a specific branch"""
        branchID = branchID
        branch2 = Branch(branchName = "name2",
                    branchAddress = "address2",
                    branchZip = "zip2",
                    branchID = "2"
                    )
        if branchID == "2": # like if it exists in the file
            return branch2
        else:
            return "ID does not exist"


    def updateBranch(self, branch): # load and update info on branch into a json file
        """Updates a specific branch with new information""" 
        branch = branch

        # replace info in mr. Jason

        return branch


    def loadCopiesInBranch(self, branchID):
        """Reads and returns information about all copies in a specific branch"""

        # load copies in branch from a json file



        copyList = []

        copy1 = PhysicalCopy(copyOfBookID = 1,
                    copyLoc = 2,
                    copyID = 1
                    )
        copy2 = PhysicalCopy(copyOfBookID = 2,
                    copyLoc = 2,
                    copyID = 2
                    )
        copy3 = PhysicalCopy(copyOfBookID = 3,
                    copyLoc = 2,
                    copyID = 3
                    )
        
        copyList.append(copy1)
        copyList.append(copy2)
        copyList.append(copy3)
        
        if branchID == "2": # like if it exists in the file
            return copyList
        else:
            return "ID does not exist"