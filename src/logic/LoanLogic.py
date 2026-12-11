from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID, copyID):
        dateToday = date.today()
        returnDate = dateToday + timedelta(days=30)
        """Register a 30 day loan for the given member and copy of book. 
        Return the loan on success. Otherwhise, return the data wrappers result. """

        readFile = self.dataWrapper.readFile()

        memberID = int(memberID)
        copyID = int(copyID)
        saveLoan: Loan = Loan(
            memberID = memberID,
            copyID = copyID,
            loanDate = dateToday.strftime("%d-%m-%y"),
            loanDueDate = returnDate.strftime("%d-%m-%y"),
            returnDate = None,
            status = "Inactive"
        )
        readFile.append(saveLoan)
        return self.dataWrapper.registerLoan(readFile)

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
        returnList = []
        """Returns the loans for the given member."""
        loans = self.dataWrapper.listLoanMember(memberID)
        return loans

    
    def registerReturnCopy(self, copyID: int) -> str:
        """Record the copy's return and report whether it was on loan. """
        data = self.dataWrapper.registerReturnCopy(copyID)

        if data == True:
            return "Copy return success!"
        else:
            return "Copy not loaned!"
        
        loanData = self.dataWrapper.listLoans()
        
        for loans in loanData:
            if memberID == loans.memberID:
                returnList.append(loans)
        return returnList

    def infoLoanCopy(self, copyID):
        getloanData = self.dataWrapper.infoLoanCopy(copyID)

        for info in getloanData:
            if info.copyID == copyID:
                return info
        return False


    def registerReturnCopy(self, copyID):
        getLoanData = self.dataWrapper.getLoanData()

        copyFound = False

        for checkCopy in getLoanData:
            for data in checkCopy["Loans"]:
                if copyID == data["CopyID"]:
                    copyFound = True

        if not copyFound:
            return False

        for loanData in getLoanData:
            itemList = []
            for data in loanData["Loans"]:
                if copyID == data["CopyID"]:
                    continue
                else:
                    itemList.append(data)
            loanData["Loans"] = itemList
        self.dataWrapper.saveLoan(getLoanData)
        return True


    def listCurrentOverdues(self):
        getLoanData = self.dataWrapper.getLoanData()

        currentOverDues: list[Loan] = []
        for info in getLoanData:
            for loanInfo in info["Loans"]:
                if loanInfo["fineStatus"] == "Active":
                    currentOverDues.append(loanInfo)
        return currentOverDues
            
