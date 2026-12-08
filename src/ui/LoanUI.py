from models.loan import Loan
from logic.LogicWrapper import LogicWrapper
from ui.Terminal import FancyTerminal

class LoanUI:
    def __init__(self, logicWrapper: LogicWrapper) -> None:
        self.logicWrapper = logicWrapper
        self.fancyTerminal = FancyTerminal

#-----------------------------------------------------------------------------------------------------

    def validID(self, inputs: str) -> int | None:
        try:
            inputID = int(input(inputs).strip())

            if inputID > 0:
                return inputID
            else:
                print("IDs are greater then 0")
        except ValueError:
            print("Please enter a valid ID (must be a number)")

#-----------------------------------------------------------------------------------------------------

    def menuLoan(self):
        while True:
            self.fancyTerminal.topBanner(self)
            print("Loans: \n"
                  "[1] Register Loan\n"
                  "[2] Member with Loans\n"
                  "[3] Information of Loaned Copy\n"
                  "[4] Return Loan")
            choice = input("Please choose an action [1-4]:\t").strip()
            print()

            if choice == "1":
                self.registerLoan()
                break
            elif choice == "2":
                self.listLoanMember()
                break
            elif choice == "3":
                self.infoLoanCopy()
                break
            elif choice == "4":
                self.registerReturnCopy()
                break
            else:
                print("Invalid input, Please try again")        

#-----------------------------------------------------------------------------------------------------
        
    def registerLoan(self):
        self.fancyTerminal.topBanner(self)

        print("Register New Loan:")
        memberID = self.validID("Enter Member ID:")
        copyID = self.validID("Enter Copy ID:")
        print()

        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")
            return

        #copy = self.logicWrapper.infoBook(copyID)

        while True:
            confirmation = input("Please enter (Y/N):")

            if confirmation.lower() == "y":
                newLoan = self.logicWrapper.registerLoan(memberID, copyID)

                if isinstance(newLoan, Loan):
                    print("Loan successfully added!")
                    print(f"Loan date: {newLoan.loanDate} | Due date: {newLoan.loanDueDate}")
                else:
                    print(newLoan)
                return

            elif confirmation.lower() == "n":
                print("Loan registration cancelled!")
                return

#-----------------------------------------------------------------------------------------------------

    def listLoans(self):
        self.fancyTerminal.topBanner(self)
        print("View all Current Loans:")
        loanList: list[Loan] = self.logicWrapper.listLoans()

        for items in loanList:
            print(items["Title"],
                  items["CopyID"],
                  items["Date"],
                  items["Name"],
                  items["MemberID"])

#-----------------------------------------------------------------------------------------------------

    def listLoanMember(self):
        self.fancyTerminal.topBanner(self)
        member = int(input("Please enter member ID: "))
        getList = self.logicWrapper.listLoanMember(member)

        if not getList:
            print("No loans found for member!")
        else:
            print(f"All current loans for member:")

        for info in getList:
            print(f"{info["CopyID"]}, {info["Date"]}")


#-----------------------------------------------------------------------------------------------------

    def infoLoanCopy(self):
        self.fancyTerminal.topBanner()
        print("Information of Loaned Copy:")
        
        copyID = self.validID("Please enter Copy ID:")
        print()

        if not self.logicWrapper.infoLoanCopy(copyID):
            print("This copy ID does not exist!")

        


#-----------------------------------------------------------------------------------------------------

    def registerReturnCopy(self):
        self.fancyTerminal.topBanner()
        print("Register Return:")
        copyID = self.validID("Please enter Copy ID:\t")
        print()

        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")

        loanCopy: Loan = self.logicWrapper.infoLoanCopy(copyID)

        copy = self.logicWrapper.infoCopy(loanCopy.copyID)
        book = self.logicWrapper.infoBook(copy.bookID)
        member = self.logicWrapper.infoMember(loanCopy.memberID)

        if loanCopy is not None:
            print(
                f"Title: {book.bookName}"
                f"Borrower: {member.memberName}"
            )
            print()
            
            print("Returned successfully!")

#-----------------------------------------------------------------------------------------------------

    def listCurrentOverdues(self): #ADDMIN
        self.fancyTerminal.topBanner()
        print("All Overdue Loans:")

