class PhysicalCopy:
    """All the physical versions of books that exist in libraries"""
    AVAILABLE = "available"
    RESERVED = "reserved"
    ONLOAN = "on loan"
    def __init__(
        self,
        bookID: int, #bookID sem þetta er eintak af
        branchID: int, #branchID
        copyID: int | None = None,
        copyTitle: str | None = None,
        copyStatus: str = AVAILABLE,
    )-> None:
        self.bookID = bookID
        self.branchID = branchID
        self.copyID = copyID
        self.copyStatus = copyStatus
        self.copyTitle = copyTitle
