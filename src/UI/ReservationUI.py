from src.models.reservation import Reservation

class ReservationUI:

    def __init__(self):
        pass
    
    def menuReservation(self):

        while True:
            print("Reservations: n\
            [1] Register New Reservationn\
            [2] Veiw Reservations for a Book n\
            [3] Veiw Reservation for a Member n\
            [4] Cancel Reservation n\
            ")

            choice = input("Please choose an action [1-4]:\t").strip()
            print()


            if choice == "1":
                #RegisterNewReservation
                break
                
            elif choice == "2":
                #ViewReservationsForaBook
                break
                
            elif choice == "3":
                #ViewReservationsforaMember
                break
                
            elif choice == "4":
                #CancelReservation
                break
                
            else:
                print("Invalid input, Please try again")        
        





    print("[1] Register New Reservation n\
    [2] View Reservations For a Book n\
    [3] View Reservations For a Member n\
    [4] Cancel Reservation")
    action = input("Please choose an action [1-4]: ").strip()
    
    # if action == "1":
    #     regReserve()
    # elif action == "2":
    #     listBookReserve()
    # elif action == "3":
    #     listBookReserve()
    # elif action == "4":
    #     listMemberReserve()
    # else:
    #     print("Invalid input")

    # def __init__(self):
    #     #logicWrapper??
    #     raise
    
    # def regReserve(self, reservationMember: str, reservedBook: str) -> None:
    #     print("Register New Reservation:")
    #     reservationMember = input("Please enter Member ID: ").strip()
    #     reservedBook = input("Please enter Book ID that the member wants to reserve: ").strip()
    #     self.api.regReserve(reservationMember, reservedBook)
    #     #print "Reservation reserved successfully."
    #     #print info on reservation
    #     #print reservation queue

    # def listBookReserve(self, reservedBook: str) -> list:
    #     print("View Reservations For a Book:")
    #     reservedBook = input("Enter Book ID: ").strip()
    #     #all reservations for bookname í logic
    #     print(self.api.listBookReserve(reservedBook))

    # def listMemberReserve(self, reservationMember : str) -> list | str:
    #     print("View Reservations for a Member:")
    #     reservationMember = input("Enter member ID: ").strip()
    #     print(f"Active reservations for member {reservationMember}:")
    #     print(self.api.listMemberReserve(reservationMember))

    # def cancelReserve(self, reservationMember: str) -> list | str:
    #     print("Cancel Reservation:")
    #     reservationMember = input("Please enter Member ID: ").strip()
    #     #Vesen, þarf að velja res úr lista, vantar [1]... fyrir framan
    #     # hvert, senda action. Kannski frekar skrifa inn bookID
    #     print(f"Current Active Reservations with member ID {reservationMember}:")
    #     print("No.   :   BOOK ID   :   TITLE   :   RESERVED ON   :   STATUS")
    #     #prenta lista af reservations
    #     reserveList = self.api.listMemberReserve(reservationMember)
    #     #velja úr lista, bookID??
    #     cancellation = input("Please choose the Reservation that needs to be Cancelled: ").strip()
    #     #prenta returnið, ætti að vera confirmation að þetta hefði 
    #     print(self.api.cancelReserve(reservationMember, cancellation))
