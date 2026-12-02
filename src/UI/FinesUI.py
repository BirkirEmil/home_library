from src.models.fine import Fine

class FinesUI:
    def __init__(self):
        pass

    def menuFiles(self):
        while True:
            print("Fines: n\
            [1] Member Fines n\
            [2] Record Fine n\
            ")

            choice = input("Please choose an action [1-2]:\t").strip()
            print()
            
            if choice == "1":
                #MemberFines
                break
            elif choice == "2":
                #RecordFine
                break
            else:
                print("Invalid input, Please try again")