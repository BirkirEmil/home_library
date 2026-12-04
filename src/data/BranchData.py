from models.branch import Branch
from models.physicalCopy import PhysicalCopy
import json

class BranchData:
        
    def __init__(self):
        self.branch = Branch

    def readFile(self):
        with open("jsonData/branchData.json", "r", newline="", encoding="utf-8")as read_file:
            branchDataJSON = json.load(read_file)
        return branchDataJSON

    def saveNewBranch(self,branch): # load info on branch from a json file
        """Saves the information about a new branch into a file"""
        newBranch = branch
        
        branchID: int = 2 # THIS IS A FUCKING DUMMY SHIT FUCK REPLACE FUCKING LATER PLEASE DONT FUCKING FORGET OR ILL CRY

        newBranch.branchID = branchID
        return branch


    def loadBranches(self): # load info on branch from a json file
        """Reads and returns information about all branches"""
        
        branchList = []
        branches = self.readFile()

        for branchName, branchInfo in branches.items():
            branch = Branch(
                    branchName = branchName,
                    branchAddress = branchInfo["address"],
                    branchZip = branchInfo["zip"],
                    branchID = branchInfo["branchID"]
                )
            branchList.append(branch)

        return branchList 


    def loadBranchInfo(self, branchID): # load info on branch from a json file
        """Reads and returns information about a specific branch"""
        branchID = branchID

        branchInfo = self.readFile()
        for branchName, branch in branchInfo.items():
            if branch["branchID"] == branchID:
                branch = Branch(
                    branchName = branchName,
                    branchAddress = branch["address"],
                    branchZip = branch["zip"],
                    branchID = branch["branchID"]
                )
                return branch
            else:
                continue
        else:
            return "ID does not exist"


    def updateBranch(self, branch): # load and update info on branch into a json file
        """Updates a specific branch with new information""" 
        branch = branch

        # replace info in mr. Jason

        return branch


    def loadCopiesInBranch(self, branchID):
        """Reads and returns information about all copies in a specific branch"""
        branchID = branchID
        copyList = []
        copiesInAllBranches = self.readFile
        
        for branchName, branch, branchCopies in copiesInAllBranches.items():
            if branch["branchID"] == branchID:
                copy = PhysicalCopy(
                    copyID = branchName,
                    copyTitle = branch["address"],
                    copyStatus = branch["zip"]
                )
                copyList.append(copy)
                return branch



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