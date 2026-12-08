from ui.MainMenuUI import MainMenuUI

from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()
    
#fines = FinesUI(myLogicWrapper)
#fines.menuFines()

loan = MainMenuUI(myLogicWrapper)
loan.registerLoan()
loan.listLoanMember()
#loan.listLoans()
#loan.registerReturnCopy()
