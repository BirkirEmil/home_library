class Branch():
    """Represents separate locations of a library."""
    def __init__(
        self,
        branchName: str,
        branchAddress: str,
        branchZip: str,
        branchID: str = None,
        regBranch: list = None,
        listBranches: list = None,
        infoBranch: list = None,
        editBranch: str = None,
        listCopiesInBranch: list = None
    ):
        self.branchName = branchName
        self.branchID = branchID
        self.branchAddress = branchAddress
        self.branchZip = branchZip
        self.regBranch = regBranch
        self.listBranches = listBranches
        self.infoBranch = infoBranch
        self.editBranch = editBranch
        self.listCopiesInBranch = listCopiesInBranch

