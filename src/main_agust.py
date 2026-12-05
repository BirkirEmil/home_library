from ui.FinesUI import FinesUI
from datetime import date, timedelta
from ui.LoanUI import LoanUI
from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()

#fines = FinesUI(myLogicWrapper)
#fines.menuFines()

registerLoans = LoanUI(myLogicWrapper)
registerLoans.registerLoan()