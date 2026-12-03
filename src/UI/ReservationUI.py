from models.reservation import Reservation
from logic.LogicWrapper import LogicWrapper 

class ReservationUI:

    def __init__(self, logicWrapper: LogicWrapper, reservation : Reservation):
        self.logicWrapper = logicWrapper
        self.reservation = reservation
    
    def menuReservation(self):

        while True:
            print("Reservations:\n"
            "[1] Register New Reservation\n"
            "[2] View Reservations for a Book\n"
            "[3] View Reservations for a Member\n"
            "[4] Cancel Reservation\n"
        )

            choice = input("Please choose an action [1-4]:\t").strip()
            print()


            if choice == "1":
                #RegisterNewReservation
                self.registerReserve()
                break
                
            elif choice == "2":
                #ViewReservationsForaBook
                self.listBookReserve()
                break
                
            elif choice == "3":
                #ViewReservationsforaMember
                self.listMemberReserve()
                break
                
            elif choice == "4":
                #CancelReservation
                self.cancelReserve()
                break
                
            else:
                print("Invalid input, Please try again")        

        
    def registerReserve(self):
        """Creates a member's reservation for a specific book. 
        Gets the member's and the book's IDs and sends to the LogicWrapper"""
        print("Register New Reservation:")

        memberID: int = input("Please enter Member ID: ").strip()
        bookID: int = input("Please enter Book ID that the member wants to reserve: ").strip()

        #sending info to logicWrapper
        reservation = self.logicWrapper.registerReserve(memberID, bookID)
        
        print("Reservation made successfully.") #vantar eitthvað ef unsuccessful
        print(f"Book: {reservation.reservedBook}\nBook ID: {reservation.reservedBook}\n"
              f"Member: {reservation.reservationMember} ({reservation.reservationMember})\nQueue position: {reservation.reservationQueue}")

        #ATH!! bæta við ef við viljum sýna listann af reservations fyrir bókina (eins og í figma)
        # print()
        # print("Reservation Queue")
        # print(self.listBookReserve(reservedBook))

    def listBookReserve(self):
        """Displays active reservations of a particular book"""
        print("View Reservations For a Book:")
        reservedBook: int = input("Enter Book ID: ").strip()
        
        reservationsForBook = self.logicWrapper.listBookReserve(reservedBook)

        if reservationsForBook == None:
            print(f"No active reservations for {'bookName'}")
        else:
            print(f"All reservations for {'bookName'}:")
            print("NO. | MEMBER ID | MEMBER NAME\t| RESERVED ON")
            no = 1
            for reservation in reservationsForBook: #fyrir hvert reservation í listanum af reservationsForBook
                print(f"{no}    | {reservation.reservationMember} | {reservation.reservationMember} | {reservation.reservationDate} ")
                no += 1
            #vantar örugglega að laga spacing í print
        


    def listMemberReserve(self):
        print("View Reservations for a Member:")
        memberID = input("Enter member ID: ").strip()

        #Fá lista af member's reservations
        reservationsForMember = self.logicWrapper.listMemberReserve(memberID)

        if reservationsForMember == None:
            print(f"No active reservations for {memberID}")
        else:
            print(f"Active reservations for member ID {memberID}:")
            print("BOOK ID : TITLE : RESERVED ON")
            for reservation in reservationsForMember:
                print(f"{reservation.reservedBook} : {reservation.reservedBook} : {reservation.reservationDate}")

            #vantar print reservations, fer eftir hvernig gögnin koma til baka

    def cancelReserve(self):
        print("Cancel Reservation:")
        reservationMember = input("Please enter Member ID: ").strip()

        #Fá lista af member's reservations
        reservationsForMember = self.logicWrapper.listMemberReserve(reservationMember)

        if reservationsForMember == None:
            print(f"No active reservations for {reservationMember}")
        else:
            print(f"Current Active Reservations with member ID {reservationMember}:")
            print("No.   :   BOOK ID   :   TITLE   :   RESERVED ON   :   STATUS")
            #vantar að prenta lista af reservations
            cancellation = input("Please enter book ID to modify: ").strip() #bookID : int
            
            #senda memberID og bookID í cancelReserve í logic layer
            self.logicWrapper.cancelReserve(reservationMember, cancellation)
            
