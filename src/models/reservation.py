from datetime import date

class Reservation:
    """Represents a particular member's reservation of a particular book."""

    RESERVATION_PERIOD: int = 7
    ACTIVE = "active"
    CANCELLED = "cancelled"
    FULFILLED = "fulfilled"

    def __init__(
            self, 
            memberID: int,
            bookID: int,
            startDate: date,
            inQueue: int | None = None,
            status: str = ACTIVE,
            expirationDate: date | None = None
    ) -> None:
        self.memberID = memberID
        self.bookID = bookID
        self.startDate = startDate
        self.inQueue = inQueue
        self.status = status
        self.expirationDate = expirationDate

