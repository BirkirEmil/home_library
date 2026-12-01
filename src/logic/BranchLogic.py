from src.models.branch import Branch

from src.data.DataWrapper import DataWrapper


class BranchLogic:
    def __init__(self):
        self.DataWrapper = DataWrapper


    def registerBranch(self, newBranchInfo):
        
        # check if zip code is okay and make an ID

        
        self.DataWrapper.registerBranch(newBranchInfo)



    def listBranches(self):
        raise
    def infoBranch(self):
        raise
    def editBranch(self):
        raise