# from src.UI.BookUI import BookUI
from src.UI.BranchUI import BranchUI
<<<<<<< HEAD
# from src.UI.FinesUI import FinesUI
=======
from src.UI.FinesUI import FinesUI
>>>>>>> origin/main
# from src.UI.LoanUI import LoanUI
# from src.UI.MemberUI import MemberUI
# from src.UI.ReservationUI import ReservationUI
from src.logic.LogicWrapper import LogicWrapper

class MainMenuUI:
    def __init__(self):
        self.logicWrapper = LogicWrapper()
        
    def menuMainMenu(self):
        while True:
            print(
                "Welcome NAME, what do you want to do:\n"
                "[1] Member\n"
                "[2] Books \n"
                "[3] Loans \n"
                "[4] Reservations\n"
                "[5] Branches\n"
                "[6] Fines\n"
            )

            choice = input("Please choose an action [1-6]:\t")
            print()

            if choice == "1":
                #MemberUI.menuMember()
                break

            elif choice == "2":
                BookUI()
                break

            elif choice == "3":
                LoanUI()
                break

            elif choice == "4":
                ReservationUI()
                break

            elif choice == "5":
                BranchUI(self.logicWrapper).menuBranch()
                break

            elif choice == "6":
                FinesUI()
                break

            else:
                print("Invalid input, Please try again")

menu = MainMenuUI()
menu.menuMainMenu()