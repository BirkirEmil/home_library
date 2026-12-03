from ui.FinesUI import FinesUI
from models.fine import Fine

from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()

#myFine = Fine(1,2,3,4)

fines = FinesUI(myLogicWrapper)
fines.menuFiles()