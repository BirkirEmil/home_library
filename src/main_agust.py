from UI.FinesUI import FinesUI
from models.fine import Fine

from logic.LogicWrapper import LogicWrapper
from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()
myDataWrapper = DataWrapper()

fines = FinesUI(myLogicWrapper)
fines.menuFiles()