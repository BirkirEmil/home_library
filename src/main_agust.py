from ui.FinesUI import FinesUI
from ui.LoanUI import LoanUI
from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()
    
#fines = FinesUI(myLogicWrapper)
#fines.menuFines()

loan = LoanUI(myLogicWrapper)
loan.registerLoan()
loan.listLoanMember()
loan.listLoans()
