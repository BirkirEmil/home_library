class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    def __init__(
        self,
        copyID: str,
        copyName: str,
        copyLoc: str
        )-> None:
        self.copyID = copyID
        self.copyName = copyName
        self.copyLoc = copyLoc
