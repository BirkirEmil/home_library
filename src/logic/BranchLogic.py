from models.branch import Branch

from data.DataWrapper import DataWrapper as DataWrapper_Type_hint # for type hints only


class BranchLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper


    def registerBranch(self, branchName, branchAddress, branchZip):
        
        # check if zip code is okay and make an ID
        branchID: int = 2 # THIS IS A FUCKING DUMMY SHIT FUCK REPLACE FUCKING LATER PLEASE DONT FUCKING FORGET OR ILL CRY

        branch = Branch(branchName, branchAddress, branchZip, branchID)
        
        return self.dataWrapper.registerBranch(branch)



    def listBranches(self):
        print("List of All Branches: ")
        
        raise
    def infoBranch(self):
        raise
    def editBranch(self):
        raise


