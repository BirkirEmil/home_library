from models.branch import Branch


from data.DataWrapper import DataWrapper as DataWrapper_Type_hint # for type hints only


class BranchLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerBranch(self, newBranch):
        """Checks, sends and returns a new branch.
        Checks if Zip code conforms to the Icelandic standard
        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation"""
        newBranch = newBranch

        if len(newBranch.branchZip) == 3 and int(newBranch.branchZip):
            return self.dataWrapper.registerBranch(newBranch)
        else:
            return newBranch


    def listBranches(self):
        """Gets and returns information about all branches.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.listBranches()


    def infoBranch(self, branchID):
        """Gets information about a specific branch.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.infoBranch(branchID)


    def editBranch(self, branch):
        """Gets information about what to change.
        Does not need to touch the information being passed along.
        """
        
        return self.dataWrapper.editBranch(branch)


    def listCopiesInBranch(self, branchID):
        """Gets information about copies in a specific branch.
        Does not need to touch the information being passed along.
        """
        
        return self.dataWrapper.listCopiesInBranch(branchID)



