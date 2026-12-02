from datetime import date

class Reservation:
    """Represents a particular member's reservation of a particular book. 
    Once a copy of the book is available to them and they borrow it, 
    or the reservation expires, the reservation is cancelled.
    """
    def __init__(
            self, 
            reservationMember: int, #memberID 
            reservedBook: int, #bookID 
            reservationDate: date = None,
            RESERVATION_PERIOD: int = 7, #þegar copy verður available hefur member 7 daga til að pikka upp, ekki hægt að reserva að eilífu 
            expirationDate: date = None, #reservationDate + RESERVATION_PERIOD 
            reservationStatus: bool = False,
            reservationQueue: int | None = None #indexið í listanum +1? óviss með þetta
    ) -> None:
        self.reservationMember = reservationMember
        self.reservedBook = reservedBook
        self.reservationDate = reservationDate
        self.RESERVATION_PERIOD = RESERVATION_PERIOD
        self.expirationDate = expirationDate
        self.reservationStatus = reservationStatus
        self.reservationQueue = reservationQueue

