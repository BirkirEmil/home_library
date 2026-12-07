from ui.FinesUI import FinesUI
from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()
    
fines = FinesUI(myLogicWrapper)
fines.menuFines()

#registerLoans = LoanUI(myLogicWrapper)
#registerLoans.registerLoan()