from datetime import date

class Reservation:
    """Represents a particular member's reservation of a particular book. 
    Once a copy of the book is available to them and they borrow it, 
    or the reservation expires, the reservation is cancelled.
    """
    RESERVATION_PERIOD: int = 7  #þegar copy verður available hefur member 7 daga til að pikka upp
    def __init__(
            self, 
            memberID: int, #memberID 
            bookID: int, #bookID 
            startDate: date | None,
            inQueue: int | None = None, #indexið í listanum +1? óviss með þetta
            status: str = None, #hafa þetta sem function?
            expirationDate: date = None,
    ) -> None:
        self.memberID = memberID
        self.bookID = bookID
        self.startDate = startDate
        self.inQueue = inQueue
        self.status = status #hafa þetta sem function?
        self.expirationDate = expirationDate

