from UI.FinesUI import FinesUI
from logic.LogicWrapper import LogicWrapper

from data.DataWrapper import DataWrapper

myLogicWrapper = LogicWrapper()

myDataWrapper = DataWrapper()

fines = FinesUI(LogicWrapper, 123)

fines.memberFines()