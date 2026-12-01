class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    def __init__(
        self,
        copyID: str,
        copyName: str,
        copyLoc: str
        )-> None: # don't think it should return none because an initialized class is not empty
        self.copyID = copyID
        self.copyName = copyName
        self.copyLoc = copyLoc
