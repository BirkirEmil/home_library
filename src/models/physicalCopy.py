class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    def __init__(
        self,
        copyName: str,
<<<<<<< HEAD
        copyLoc: str
        )-> None:
        self.copyID = copyID
=======
        copyLoc: str = None, #branchID? þá int
        copyID: int | None = None,
    )-> None:
>>>>>>> origin/main
        self.copyName = copyName
        self.copyID = copyID
        
        self.copyLoc = copyLoc
