from ui.FinesUI import FinesUI
from datetime import date, timedelta

from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()


FINE_RATE = 100

dateToday = date.today()
dueDate = dateToday - timedelta(days=30)
fine = dateToday - dueDate
print(fine.days)

print("Day today:",dateToday, "Due Date:",dueDate)

if dateToday > dueDate:
    print(f"Þú skuldar: {fine.days * FINE_RATE}.kr")
else:
    print("Þú skuldar 0")


fines = FinesUI(myLogicWrapper)
fines.menuFines()