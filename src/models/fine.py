from datetime import date
from models.member import Member

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        memberID: int,
        date: date,
        datePaid: date,
        fineStatus: str
    ) -> None:
        self.fineMember = memberID
        self.fineDate = date
        self.fineDatePaid = datePaid
        self.fineStatus = fineStatus

    def __repr__(self):
        return f"fine: {self.fineMember}"