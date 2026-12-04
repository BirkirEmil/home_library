from datetime import date
from models.member import Member

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        memberID: int,
        memberData: Member,
        date: date,
        datePaid: date,
        fineStatus: str
    ) -> None:
        self.fineMember = memberID
        self.fineMemberData = memberData
        self.fineDate = date
        self.fineDatePaid = datePaid
        self.fineStatus = fineStatus

    def __repr__(self):
        return f"fine: {self.fineMember},{self.fineMemberData}"