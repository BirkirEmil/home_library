class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    def __init__(
        self,
        copyOfBookID: int, #bookID sem þetta er eintak af
        copyLoc: int, #branchID
        copyID: int | None = None,
        copyStatus: str | None = None,
        copyTitle: str | None = None
    )-> None:
        self.copyOfBookID = copyOfBookID
        self.copyLoc = copyLoc
        self.copyID = copyID
        self.copyStatus = copyStatus
        self.copyTitle = copyTitle
