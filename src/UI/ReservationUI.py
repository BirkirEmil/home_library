class ReservationUI:
    print("[1] Register New Reservation n\
    [2] View Reservations For a Book n\
    [3] View Reservations For a Member n\
    [4] Cancel Reservation")
    action = input("Please choose an action [1-4]: ").strip()
    if action == "1":
        regReserve()
    elif action == "2":
        listBookReserve()
    elif action == "3":
        

    def __init__(self):
        raise
    
    def regReserve(self):
        memberID = input("Please enter Member ID: ").strip()
    def listBookReserve(self):
        raise
    def listMemberReserve(self):
        raise
    def cancelReserve(self):
        raise