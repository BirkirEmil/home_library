from datetime import date
from models.member import Member

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        fineMemberID: int,
        fineMemberData: Member,
        fineDate: date,
        fineDatePaid: date,
        fineStatus: str
    ) -> None:
        self.fineMember = fineMemberID
        self.fineMemberData = fineMemberData
        self.fineDate = fineDate
        self.fineDatePaid = fineDatePaid
        self.fineStatus = fineStatus

    def __repr__(self):
        return f"fine: {self.fineMember},{self.fineMemberData}"