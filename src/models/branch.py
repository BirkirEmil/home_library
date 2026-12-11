class Branch():
    """Represents separate locations of a library."""
    
    def __init__(
        self,
        branchName: str,
        branchAddress: str,
        branchZip: int,
        branchID: int | None = None
    ) -> None:
        self.branchName = branchName
        self.branchAddress = branchAddress
        self.branchZip = branchZip
        self.branchID = branchID