class Loan:
    """Initializes Loan class module.
    Serves as the base for any functions that include loan of books
    """
    def __init__(
        self,
        memberLoaned: str,
        copyLoaned: str,
        loanDate: str,
        loanDueDate: str,
        returnDate: int
        ) -> None: # don't think it should return none because an initialized class is not empty
        self.memberLoaned = memberLoaned #vantar memberID
        self.copyLoaned = copyLoaned #vantar copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate

        LOAN_PERIOD = 30
