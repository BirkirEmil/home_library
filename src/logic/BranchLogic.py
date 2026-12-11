# models
from models.branch import Branch
from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError


class BranchLogic:
    """Sorts and edits branch data and sends to the data layer for saving and the UI layer to display"""
    
    def __init__(self, dataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def _validZip(self, branchZip: str) -> bool:
        """Checks if Zip code conforms to the Icelandic standard."""
        return len(branchZip) == 3 and branchZip.isdigit()

    def listBranches(self) -> list[Branch]:
        """Gets and returns information about all branches.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.listBranches()

    def infoBranch(self, branchID: str) -> Branch:
        """Gets a list with information about all branches.
        Goes through the list of branches, finds the right one and returns it.
        """
        if not branchID.isdigit():
            raise ValueError ("Wrong input, try again")
        branches: list[Branch] = self.dataWrapper.listBranches()

        for branch in branches:
            if branch.branchID == branchID:
                return branch
        raise NotFoundError("ID does not exist, please try again")

    def listCopiesInBranch(self, branchID: str) -> list[PhysicalCopy]:
        """Gets information about all copies in all branches.
        Returns all copies in a specific branch.
        """
        all_copies: list[PhysicalCopy] = self.dataWrapper.listCopiesInBranch()
        copyList: list[PhysicalCopy] = []

        for copy in all_copies:
            if copy.branchID == branchID:
                copyList.append(copy)

        return copyList

    def registerBranch(self, newBranch: Branch) -> Branch:
        """Checks, sends and returns a new branch.

        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation."""
        newBranch = newBranch

        if self._validZip(newBranch.branchZip):
            existingBranches: list[Branch] = self.dataWrapper.listBranches()
            newBranch.branchID = str(max((int(branch.branchID)
                                            for branch in existingBranches), default=0) + 1)
            return self.dataWrapper.registerBranch(newBranch)
        else:
            return newBranch

    def editBranch(self, branch: Branch) -> Branch:
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along.
        """
        branches: list[Branch] = self.dataWrapper.listBranches()

        for oldBranch in branches:
            if oldBranch.branchID == str(branch.branchID):
                if not self._validZip(branch.branchZip):
                    raise NotFoundError("Incorrect zip code format, try again")
                return self.dataWrapper.editBranch(branch)

        raise NotFoundError("ID does not exist, please try again")