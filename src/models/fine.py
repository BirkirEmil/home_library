from datetime import date

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        fineMemberID: int,
        fineMemberData: str,
        fineDate: date,
        fineDatePaid: date,
        fineStatus: str
    ) -> None:
        self.fineMember = fineMemberID
        self.fineMemberData = fineMemberData
        self.fineDate = fineDate
        self.fineDatePaid = fineDatePaid
        self.fineStatus = fineStatus