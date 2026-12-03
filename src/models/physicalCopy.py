class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    def __init__(
        self,
        copyOfBookID: int, #bookID sem þetta er eintak af
        copyLoc: int, #branchID
        copyID: int | None = None,
    )-> None:
        self.copyOfBookID = copyOfBookID
        self.copyID = copyID
        
        self.copyLoc = copyLoc
