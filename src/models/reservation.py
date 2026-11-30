<<<<<<< HEAD
<<<<<<< HEAD
+ reservationDate : str
+ expirationDate : str 
+ reservationMember : memberID
+ reservedBook : bookID
+ reservationStatus : boolean
+ reservationQueue : list
=======
=======
>>>>>>> 4680b2b09912c5691c3da5c6e2f3e9949b14c784
class Reservation:
    """
    Represents a particular member's reservation of a particular book. 
    Once a copy of the book is available to them and they borrow it, 
    or the reservation expires, the reservation is cancelled.
    """
    def __init__(
            self, 
            reservationMember: str, 
            reservedBook: str, 
            reservationDate: str = None, 
            expirationDate: str = None,
            reservationStatus: bool = False,
            reservationQueue: int | None #indexið í listanum +1? óviss með þetta
    ) -> None:
        self.reservationMember = reservationMember
        self.reservedBook = reservedBook
        self.reservationDate = reservationDate
        self.expirationDate = expirationDate
        self.reservationStatus = reservationStatus
        self.reservationQueue = reservationQueue
    
    def regReserve(self, reservationMember, reservedBook):
        raise
    def listBookReserve(self, reservedBook):
        raise
    def listMemberReserve(self, reservationMember):
        raise
    def cancelReserve(self, reservationMember, reservedBook):
        raise



# + reservationMember : memberID
# + reservedBook : bookID
# + reservationDate : str
# + expirationDate : str 
# + reservationStatus : boolean
# + reservationQueue : list
<<<<<<< HEAD
>>>>>>> 8566a13985637ea5360215bb901e6e0f6bc74f27
=======
=======
+ reservationDate : str
+ expirationDate : str 
+ reservationMember : memberID
+ reservedBook : bookID
+ reservationStatus : boolean
+ reservationQueue : list
>>>>>>> e7f9b7b (Gera Class Modules)
>>>>>>> 4680b2b09912c5691c3da5c6e2f3e9949b14c784
