"""Reports, moderation queue, moderators, bans, warnings."""
from dataclasses import dataclass
from .exceptions import ModerationActionError
from .users import User

@dataclass
class Report:
    report_id: int
    reporter: User
    target_type: str
    target_id: int
    reason: str
    handled: bool = False
    def mark_handled(self) -> None: self.handled = True

@dataclass
class Warning:
    user: User
    moderator: User
    text: str

@dataclass
class Ban:
    user: User
    moderator: User
    reason: str
    until: int
    permanent: bool = False
    def lift(self) -> None: self.until = 0
    def is_active(self, now: int) -> bool: return self.permanent or now < self.until

class Moderator:
    def __init__(self, user: User, level: int = 1):
        self.user = user
        self.level = level
        self.actions_taken = 0
    def warn(self, target: User, text: str) -> Warning:
        self.actions_taken += 1
        return Warning(target, self.user, text)
    def ban(self, target: User, reason: str, until: int, permanent: bool = False) -> Ban:
        if target is self.user: raise ModerationActionError("moderator cannot ban themselves")
        self.actions_taken += 1
        return Ban(target, self.user, reason, until, permanent)

class ModerationQueue:
    def __init__(self) -> None: self.pending: list[Report] = []
    def enqueue(self, report: Report) -> None: self.pending.append(report)
    def take_next(self) -> Report:
        if not self.pending: raise ModerationActionError("queue is empty")
        return self.pending.pop(0)
    def size(self) -> int: return len(self.pending)