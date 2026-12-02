from src.models.loan import Loan

class LoanUI:

    def __init__(self):
        pass

    def menuLoan(self):
        while True:
            print("Loans: n\
            [1] Register Loan n\
            [2] Member with Loans n\
            [3] Information of Loaned Copy n\
            [4] Return Loan n\
            ")

            choice = input("Please choose an action [1-4]:\t").strip()
            print()


            if choice == "1":
                #RegisterNewBook
                break
                
            elif choice == "2":
                #ListofallBooks
                break
                
            elif choice == "3":
                #RegisterNewPhysical-Copy
                break
                
            elif choice == "4":
                #ViewPhysicalCopiesofaBook
                break
                
            else:
                print("Invalid input, Please try again")        
        
