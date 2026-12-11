from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta
from models.exceptions import AlreadyExistsError, NotFoundError

class LoanLogic:
    """Sorts and edits loan data and sends to the data layer for saving and the UI layer to display"""

    def __init__(self, dataWrapper: DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID: str, copyID: str) -> Loan | str | None:
        """Register a 30 day loan for the given member and copy of book. 
        Return the loan on success. Otherwhise, return the data wrappers result. """
        dateToday = date.today()
        returnDate = dateToday + timedelta(days=30)
        
        memberID = int(memberID)
        copyID = int(copyID)
        readFile = self.dataWrapper.readFile()

        for member in readFile:
            for loan in member["Loans"]:
                if loan["copyID"] == copyID:
                    raise AlreadyExistsError("Copy is already on loan! Try another copy")

        saveLoan: Loan = Loan(
            memberID= memberID,
            copyID = copyID,
            loanDate = dateToday.strftime("%d-%m-%y"),
            loanDueDate = returnDate.strftime("%d-%m-%y"),
            returnDate = None,
            status = "Inactive"
        )
        return self.dataWrapper.registerLoan(saveLoan)

    def listLoans(self):
        """Returns a list of all current loans."""
        loanData = self.dataWrapper.listLoans()

        returnList = []

        for data in loanData:
            if data != []:
                returnList.append(data)
        return returnList

    def listLoanMember(self, memberID):
        memberID = int(memberID)
        returnList = []

        loanData = self.dataWrapper.listLoans()

        for loans in loanData:
            if memberID == loans.memberID and loans.status == "Active":
                continue
            elif memberID == loans.memberID:
                returnList.append(loans)
        return returnList


    def listLoanHistory(self, memberID):
        memberID = int(memberID)
        memberData = self.dataWrapper.listLoanMember()
        returnList = []
        for member in memberData:
            returnList.append(member)
        """Returns the loans for the given member."""
        return returnList

    def infoLoanCopy(self, copyID):
        getloanData = self.dataWrapper.infoLoanCopy(copyID)

        for info in getloanData:
            if info.copyID == copyID:
                return info
        return False


    def registerReturnCopy(self, copyID):
        copyID = int(copyID)
        self.dataWrapper.returnCopy(copyID)

    def listCurrentOverdues(self):
        getLoanData = self.dataWrapper.listCurrentOverdues()

        currentOverDues: list[Loan] = []
        for info in getLoanData:
            for loanInfo in info["Loans"]:
                if loanInfo["fineStatus"] == "Active":
                    currentOverDues.append(loanInfo)
        if currentOverDues == []:
            raise NotFoundError("No current overdues found!")
        return currentOverDues

    def listLoanCopyHistory(self, copyID:int):
        copyID = int(copyID)
        return self.dataWrapper.loadLoanCopyHistory(copyID)