from models.fine import Fine
from models.loan import Loan
from logic.LogicWrapper import LogicWrapper

class FinesUI:
    def __init__(self, logicWrapper: LogicWrapper)-> None:
        self.logicWrapper = logicWrapper

    def __repr__(self, getLoanMember):
        f"{self.memberFines(getLoanMember)}"
        
    def menuFiles(self):
        while True:
            print("Fines: \n"
            "[1] Member Fines \n"
            "[2] Record Fine \n"
            )

            choice = input("Please choose an action [1-2]: ").strip()
            print()
            
            if choice == "1":
                self.memberFines()
                break
            elif choice == "2":
                self.recordFine()
            else:
                print("Invalid input, Please try again")

    def memberFines(self):
        memberID = int(input("Please enter member's ID: "))

        getLoanMember = self.logicWrapper.listFinesMember(memberID)
        return getLoanMember

    def recordFine(self):
        memberID = int(input("Please enter member's ID: "))

        getLoanMember = self.logicWrapper.listFinesMember(memberID)
        print(getLoanMember)

print(repr())