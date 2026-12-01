class Branch():
    """Represents separate locations of a library."""
    def __init__(
        self,
        branchName: str,
        branchID: str,
        branchAddress: str,
        branchZip: str,
    ) -> None:
        self.branchName = branchName
        self.branchID = branchID
        self.branchAddress = branchAddress
        self.branchZip = branchZip