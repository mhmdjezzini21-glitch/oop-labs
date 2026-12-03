"""Notifications and notifier."""
from dataclasses import dataclass, field
from .users import User

@dataclass
class Notification:
    notification_id: int
    recipient: User
    kind: str
    payload: dict = field(default_factory=dict)
    read: bool = False
    def mark_read(self) -> None: self.read = True

class Notifier:
    def __init__(self) -> None:
        self.sent: list[Notification] = []
        self._next_id = 1
    def send(self, recipient: User, kind: str, payload: dict | None = None) -> Notification:
        n = Notification(self._next_id, recipient, kind, payload or {})
        self._next_id += 1
        self.sent.append(n)
        recipient.notify(n)
        return n
    def unread_for(self, user: User) -> list[Notification]:
        return [n for n in user.notifications if not n.read]