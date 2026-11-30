class Fine:
    def __init__(self, fineMember: str, fineDate: str, fineDatePaid: str, fineStatus: str) -> None:
        self.fineMember = fineMember #vantar memberID
        self.fineDate = fineDate
        self.fineDatePaid = fineDatePaid
        self.fineStatus = fineStatus