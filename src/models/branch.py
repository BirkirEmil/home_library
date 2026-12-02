class Branch():
    """Represents separate locations of a library."""
    def __init__(
        self,
        branchName: str,
        branchAddress: str,
<<<<<<< HEAD
        branchZip: str,
=======
        branchZip: int,
        branchID: int | None = None
>>>>>>> origin/main
    ) -> None:
        self.branchName = branchName
        self.branchAddress = branchAddress
        self.branchZip = branchZip
        self.branchID = branchID