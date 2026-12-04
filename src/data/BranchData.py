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
        existingBranches = self.readFile()
        
        for branchName in existingBranches.items():


        branchID: int = 2 # THIS IS A FUCKING DUMMY SHIT FUCK REPLACE FUCKING LATER PLEASE DONT FUCKING FORGET OR ILL CRY

        newBranch.branchID = branchID
        return branch


    def loadBranches(self):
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


    def loadBranchInfo(self, branchID):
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


    def updateBranch(self, newBranchInfo): # load and update info on branch into a json file
        """Updates a specific branch with new information""" 
        newBranchInfo = newBranchInfo
        branches = self.readFile

        for branchName, branch in branches.items():
            if branch["branchID"] == newBranchInfo.branchID:
                notUpdatedFile = self.readFile()
                oldBranchInfo = Branch(
                        branchName = branchName,
                        branchAddress = branch["address"],
                        branchZip = branch["zip"],
                        branchID = branch["branchID"]
                        )
                newBranchInfoFile = notUpdatedFile.replace(oldBranchInfo, newBranchInfo) # am i replacing the whole file?
                with open("jsonData/branchData.json", "w", newline="", encoding="utf-8")as read_file:
                    json.write(newBranchInfoFile)
                return newBranchInfo
            else:
                continue


    def loadCopiesInBranch(self, branchID):
        """Reads and returns information about all copies in a specific branch"""
        branchID = branchID
        copyList = []
        copiesInAllBranches = self.readFile
        
        for branchName, branch, branchCopies in copiesInAllBranches.items():
            if branch["branchID"] == branchID:
                copy = PhysicalCopy(
                    copyID = branchCopies,
                    copyTitle = branchCopies["Title"],
                    copyStatus = "unknown" #branchCopies["Status"]
                )
                copyList.append(copy)
            else:
                continue
        if len(copyList) > 0:
            return copyList
        else:
            return "ID does not exist"