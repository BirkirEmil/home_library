from models.member import Member
from data.DataWrapper import DataWrapper

class MemberLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerMember(self, ):
        raise
    def listMembers(self):
        raise
    def infoMember(self):
        raise
    def editMember(self):
        raise

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDLoan(self, memberID: int):
        member = self.dataWrapper.infoMember(memberID)

        if member is not None:
            return True
        return False