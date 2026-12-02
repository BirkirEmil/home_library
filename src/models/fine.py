from datetime import date

class Fine:
    """The money owed by a member for not 
    returning a physical copy before its due date.
    """
    def __init__(
        self,
        fineMember: str,
        fineDate: date,
        fineDatePaid: date,
        fineStatus: str
<<<<<<< HEAD
        ) -> None:
=======
    ) -> None:
>>>>>>> origin/main
        self.fineMember = fineMember #vantar memberID
        self.fineDate = fineDate
        self.fineDatePaid = fineDatePaid
        self.fineStatus = fineStatus