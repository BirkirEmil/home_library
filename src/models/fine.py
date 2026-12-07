from datetime import date

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        memberID: int,
        name: str,
        returnDate: date,
        datePaid: date,
        fineStatus: bool
    ) -> None:
        self.fineMember = memberID
        self.fineName = name
        self.fineDate = returnDate
        self.fineDatePaid = datePaid
        self.fineStatus = fineStatus

    def __repr__(self):
        return f"fine: {self.fineMember}"