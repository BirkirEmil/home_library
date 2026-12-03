from data.DataWrapper import DataWrapper
from datetime import date
from logic.LogicWrapper import LogicWrapper
from UI.ReservationUI import ReservationUI

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()

res = ReservationUI(myLogicWrapper)
res.menuReservation()