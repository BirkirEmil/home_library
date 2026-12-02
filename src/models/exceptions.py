"""Errors that the logic layer raises when a rule is broken.

These exceptions are a part of the logic layer,
they are raised when when the UI catches them
and shows a message to the user.
"""
<<<<<<< HEAD

class LibraryError(Exception):
    """Base class for unique errors that the logic layer raises"""


class ValidationError(LibraryError):
    """A input value breaks one of the set rules"""


class AlreadyExistsError(LibraryError):
    """Something being registered is already in the system"""


class NotFoundError(LibraryError):
    """Something asked for was not found
    e.g. a member does not exists
    """


class CopyStillExistsError(LibraryError):
    """A book or a branch can't be deleted while a copy exists."""


class MemberAlreadyInQueue(LibraryError):
    """The member is already registered in queue to a certain book"""
=======
class Exceptions:

    class LibraryError():
        """Base class for unique errors that the logic layer raises"""


    class ValidationError(LibraryError):
        """A input value breaks one of the set rules"""


    class AlreadyExistsError(LibraryError):
        """Something being registered is already in the system"""


    class NotFoundError(LibraryError):
        """Something asked for was not found
        e.g. a member does not exists
        """


    class CopyStillExistsError(LibraryError):
        """A book or a branch can't be deleted while a copy exists."""


    class MemberAlreadyInQueue(LibraryError):
        """The member is already registered in queue to a certain book"""
>>>>>>> origin/main

