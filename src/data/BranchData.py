# models
from models.branch import Branch
from models.physicalCopy import PhysicalCopy
# data
from data.Helper import Helpers


class BranchData:
    def __init__(self):
        self.helpers = Helpers()
        self.fileName = "branchData.json"


    def loadBranches(self) -> list[Branch]:
        """Reads and returns information about all branches."""
        branchList: list[None] = []
        branches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)
        for branchID, branchInfo in branches.items():
            branch: Branch = Branch(
                    branchID = branchID,
                    branchName = branchInfo["Name"],
                    branchAddress = branchInfo["Address"],
                    branchZip = branchInfo["Zip"],
                )
            branchList.append(branch)
        return branchList

    def loadCopiesInBranch(self) -> list[PhysicalCopy]:
        """Reads and returns information about all copies in all branches."""
        copyList: list[PhysicalCopy] = []
        copiesInAllBranches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)
        for branchIdentifier, branch in copiesInAllBranches.items():
            for book in branch["Books"]:
                copy: PhysicalCopy = PhysicalCopy(
                                copyID = book["copyID"],
                                copyTitle = book["Title"],
                                copyStatus = "Available", #branchCopies["Status"]?
                            # not needed for the copies, needed for the model
                                copyOfBookID = book["copyID"],
                                copyLoc = branchIdentifier
                                )
                copyList.append(copy)
        return copyList


    def loadCopiesOfBook(self, bookID): # wtf is this doing here? needs docstring and type hints
        branches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)
        copies = []

        for branchID, branch in branches.items():
            for book in branch["Books"]:
                if book["bookID"] == bookID:  # LOGIC LAYER
                    copy = PhysicalCopy(
                        copyOfBookID=bookID,
                        copyLoc=int(branchID),
                        copyID=book["copyID"],
                        copyTitle=book["Title"],
                    )
                    copies.append(copy)

        return copies


    def saveNewBranch(self, branch) -> Branch:
        """Saves the information about a new branch into a file."""
        existingBranches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)

        existingBranches[str(branch.branchID)] = {
            "Name": branch.branchName,
            "Address": branch.branchAddress,
            "Zip": int(branch.branchZip),
            "Books": [],
        }
        self.helpers._writeFile(self.fileName, existingBranches)
        return branch


    def updateBranch(self, newBranchInfo) -> Branch:
        """Updates a specific branch with new information"""
        branches: dict[str, dict[str, str, int, list[PhysicalCopy]]] = self.helpers._readFile(self.fileName)

        branch: Branch = branches[str(newBranchInfo.branchID)]
        branch["Name"] = newBranchInfo.branchName
        branch["Address"] = newBranchInfo.branchAddress
        branch["Zip"] = int(newBranchInfo.branchZip)

                branch["Name"] = newBranchInfo.branchName
                branch["Address"] = newBranchInfo.branchAddress
                branch["Zip"] = int(newBranchInfo.branchZip)

                self.helpers._writeFile(self.fileName, branches)
                return newBranchInfo

    def saveCopy(self, book, branchID):
        branches = self.helpers._readFile(self.fileName)
        branchID = str(branchID)

        if branchID not in branches:
            raise NotFoundError("Branch not found.")

        copyID = (
            max(
                (
                    int(copy["copyID"])
                    for branch in branches.values()
                    for copy in branch["Books"]
                ),
                default=0,
            )
            + 1
        )

        branches[branchID]["Books"].append(
            {
                "copyID": copyID,
                "bookID": book.bookID,
                "Title": book.bookName,
            }
        )
        self.helpers._writeFile(self.fileName, branches)
        return newBranchInfo
