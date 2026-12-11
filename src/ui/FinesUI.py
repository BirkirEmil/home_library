#from models.fine import Fine
#from models.loan import Loan
from logic.LogicWrapper import LogicWrapper

class FinesUI:
    def __init__(self, logicWrapper: LogicWrapper)-> None:
        self.logicWrapper = logicWrapper
        
    def menuFines(self) -> None:
        """Gives 2 options to choose from, you can check member fines or their record."""
        while True:
            print("Fine menu: \n"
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
                break
            else:
                print("Invalid input, Please try again")

    def memberFines(self) -> None:
        """Returns a list of fines for a chosen member."""
        memberID = int(input("Please enter member's ID: "))
        getLoanInfo = self.logicWrapper.listFinesMember(memberID)

        for i in getLoanInfo:
            print(f"{i["copyID"]}")

    #def recordFine(self):
    #    memberID = int(input("Please enter member's ID: "))
    #
    #    getLoanMember = self.logicWrapper.listFinesMember(memberID)
    #    print(getLoanMember)