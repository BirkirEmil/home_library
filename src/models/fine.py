class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        fineMember: str,
        fineDate: str,
        fineDatePaid: str,
        fineStatus: str
        ) -> None: # don't think it should return none because an initialized class is not empty
        self.fineMember = fineMember #vantar memberID
        self.fineDate = fineDate
        self.fineDatePaid = fineDatePaid
        self.fineStatus = fineStatus