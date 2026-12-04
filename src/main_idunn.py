from data.DataWrapper import DataWrapper
from models.reservation import Reservation
from logic.LogicWrapper import LogicWrapper
from ui.ReservationUI import ReservationUI

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()

res = ReservationUI(myLogicWrapper)
res.menuReservation()