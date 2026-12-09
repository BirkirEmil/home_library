from ui.MainMenuUI import MainMenuUI
from ui.LoanUI import LoanUI

from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper


myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()
    
fines = LoanUI(myLogicWrapper)
fines.registerLoan()

