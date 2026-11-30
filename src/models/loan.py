class Loan:
    def __init__(self, memberLoaned: str, copyLoaned: str, loanDate: str, loanDueDate: str, returnDate: int) -> None:
        self.memberLoaned = memberLoaned #vantar memberID
        self.copyLoaned = copyLoaned #vantar copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate

        LOAN_PERIOD = 30
