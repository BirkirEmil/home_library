from models.reservation import Reservation
import json
from datetime import date
from models.reservation import Reservation
from models.exceptions import LibraryError

class ReservationData:
    def __init__(self):
        self.reservation = Reservation

    def readFile(self) -> dict:
        with open("jsonData/bookData.json", "r", newline="", encoding="utf-8")as read_file:
            bookDataJSON = json.load(read_file)
        return bookDataJSON
        
    def saveReserve(self, reservation: Reservation) -> Reservation:
        books = self.readFile()
        newResID = reservation.bookID
        for book in books:
            if book == newResID:
                book["reservation"].append(reservation)
        
        reservations.append(reservation)
    def loadBookReserve(self):
        pass
    def loadMemberReserve(self):
        pass
    def updateReserve(self):
        pass