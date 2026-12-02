from src.models.branch import Branch

from src.data.DataWrapper import DataWrapper


class BranchLogic:
    def __init__(self):
        pass


    def registerBranch(self, dataWrapper, newBranchInfo):
        
        # check if zip code is okay and make an ID
        DUMMY: int = 221

        newBranchInfo.append(DUMMY)
        
        return dataWrapper.registerBranch(newBranchInfo)



    def listBranches(self):
        print("List of All Branches: ")
        
        raise
    def infoBranch(self):
        raise
    def editBranch(self):
        raise


