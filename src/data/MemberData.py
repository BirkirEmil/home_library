from models.member import Member
import json

class MemberData:
    def __init__(self):
        pass

#-----------------------------------------------------------------------------------------------------

    def _readFile(self) -> dict:
        try:
            with open("jsonData/members.json", "r", newline="", encoding="utf-8") as read_file:
                branchDataJSON = json.load(read_file)
            return branchDataJSON
        except FileNotFoundError:
            raise FileNotFoundError("Json file is missing")

    def _writeFile(self, writeData: dict) -> None:
        with open("jsonData/member.json", "w", newline="", encoding="utf-8") as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member: Member):
        existingmembers = self.readFile()

        newMemberID = 0
        for memberName in existingmembers.items():
            newMemberID += 1
        member.memberID = newMemberID + 1
        existingMembers[member.memberID] = {
            "name": member.memberName,
            "phone": member.memberPhone,
            "email": member.memberEmail,
        }
        self._writeFile(existingMember)
        return branch
        

#-----------------------------------------------------------------------------------------------------

    def updateMember(self, member: Member):
        members = self.readFile()


#-----------------------------------------------------------------------------------------------------

    """Get info of one member"""
    def loadMember(self, memberID: int):
        members = self.readFile()

        for info in members:
            print(info)
            #if info["id"] == memberID:
            #    return info

#-----------------------------------------------------------------------------------------------------

    def loadMembers(self):
        members = self.readFile()
        memberList = []

        for member in members:
            memberAll = Member(memberName = member.memberName,
                               memberPhone = member.memberPhone,
                               memberEmail = member.memberEmail,
                               memberID = member.memberID)
            memberList.append(memberAll)
        return memberList