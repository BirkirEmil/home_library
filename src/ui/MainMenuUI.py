from ui.Terminal import FancyTerminal

from ui.BookUI import BookUI
from ui.BranchUI import BranchUI
from ui.FinesUI import FinesUI # gives and error when run
from ui.LoanUI import LoanUI # gives and error when run
from ui.MemberUI import MemberUI
from ui.ReservationUI import ReservationUI

from logic.LogicWrapper import LogicWrapper

class MainMenuUI:
    def __init__(self):
        self.fancyTerminal = FancyTerminal()
        self.fancyTerminal = FancyTerminal()
        self.logicWrapper = LogicWrapper()

        self.memberMenu = MemberUI()
        self.bookMenu = BookUI()
        self.loanMenu = LoanUI()
        self.reservationMenu = ReservationUI()
        self.branchMenu = BranchUI()
        self.fineMenu = FinesUI()
        # initialize all classes here that are gonna be used 
    def menuMainMenu(self):
        while True:
            self.fancyTerminal.topBanner()
            print(
                "Welcome NAME, what do you want to do:\n\n"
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
                MemberUI(self.logicWrapper).menuMember()
                break

            elif choice == "2":
                BookUI(self.fancyTerminal, self.logicWrapper).menuBook()
                break

            elif choice == "3":
                LoanUI(self.logicWrapper).menuLoan()
                break

            elif choice == "4":
                ReservationUI(self.logicWrapper).menuReservation()
                break

            elif choice == "5":
                BranchUI(self.fancyTerminal, self.logicWrapper).menuBranch()
                break

            elif choice == "6":
                FinesUI(self.logicWrapper).memberFines()
                break

            else:
                print("Invalid input, Please try again")