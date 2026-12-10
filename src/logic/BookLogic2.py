from models.book import Book
from models.exceptions import NotFoundError

from data.DataWrapper import DataWrapper as DataWrapper_Type_hint # for type hints only


class BookLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def _validZip(self, branchZip) -> bool:
        """Checks if Zip code conforms to the Icelandic standard"""
        return len(str(branchZip)) == 3 and str(branchZip).isdigit()


    def listBooks(self):
        """Gets and returns information about all branches.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.listBooks()


    def infoBook(self, bookID):
        """Gets a list with information about all branches.
        Goes through the list of branches, finds the right one and returns it.
        """
        branches: list[Book] = self.dataWrapper.listBooks()

        for book in branches:
            if book.bookID == bookID:
                return book

        raise NotFoundError("ID does not exist, please try again")


    def listBookCopies(self, branchID: str) -> list[PhysicalCopy]:
        """Gets information about all copies in all branches.
        Returns all copies in a specific branch.
        """
        all_copies: list[PhysicalCopy] = self.dataWrapper.listBookCopies()
        copyList: list[PhysicalCopy] = []

        for copy in all_copies:
            if copy.copyLoc == branchID:
                copyList.append(copy)

        return copyList


    def registerBranch(self, newBranch):
        """Checks, sends and returns a new branch.
        
        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation"""
        newBranch = newBranch

        if self._validZip(newBranch.branchZip):
            existingBranches: list[Branch] = self.dataWrapper.listBranches()
            newBranch.branchID = str(max((int(branch.branchID) for branch in existingBranches), default=0) + 1)
            return self.dataWrapper.registerBranch(newBranch)
        else:
            return newBranch


    def editBook(self, branch):
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along.
        """
        branches: list[Book] = self.dataWrapper.listBooks()

        for oldBranch in branches:
            if oldBranch.bookID == int(branch.bookID):
                #if not self._validZip(branch.branchZip):
                    #raise NotFoundError("Incorrect zip code format, try again")
                return self.dataWrapper.editBook(branch)
        raise NotFoundError("ID does not exist, please try again")