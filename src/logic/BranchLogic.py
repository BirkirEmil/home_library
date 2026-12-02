from models.branch import Branch

from data.DataWrapper import DataWrapper as DataWrapper_Type_hint # for type hints only


class BranchLogic:
    def __init__(self, dataWrapper):
        self.DataWrapper = dataWrapper


    def registerBranch(self, branchName, branchAddress, branchZip, branchID):
        
        # check if zip code is okay and make an ID
        branchID: int = 2 # THIS IS A FUCKING DUMMY SHIT FUCK REPLACE FUCKING LATER PLEASE DONT FUCKING FORGET OR ILL CRY

       
        
        return self.DataWrapper.registerBranch(branchName, branchAddress, branchZip, branchID)



    def listBranches(self):
        raise
    def infoBranch(self):
        raise
    def editBranch(self):
        raise