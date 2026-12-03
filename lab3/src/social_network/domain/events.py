"""Events and invitations."""
from dataclasses import dataclass
from .users import User

@dataclass
class Invitation:
    event: "Event"
    invitee: User
    accepted: bool = False
    declined: bool = False
    def accept(self) -> None:
        self.accepted = True
        self.event.attendees.append(self.invitee)
    def decline(self) -> None: self.declined = True

class Event:
    def __init__(self, name: str, owner: User, location: str, starts_at: int, capacity: int = 100):
        self.name = name
        self.owner = owner
        self.location = location
        self.starts_at = starts_at
        self.capacity = capacity
        self.attendees: list[User] = []
        self.invitations: list[Invitation] = []
        self.posts: list = []
    def invite(self, user: User) -> Invitation:
        inv = Invitation(self, user)
        self.invitations.append(inv)
        return inv
    def is_full(self) -> bool: return len(self.attendees) >= self.capacity
    def cancel(self) -> None:
        self.attendees.clear()
        self.invitations.clear()