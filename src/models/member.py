class Member:
    """Initializes Member class module.
    Serves as the base for any functions where member is needed
    """
    def __init__(
        self,
        memberID: str,
        memberName: str,
        memberPhone: str,
        memberEmail: str
        ) -> None: # don't think it should return none because an initialized class is not empty
        self.memberID = memberID
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail

        