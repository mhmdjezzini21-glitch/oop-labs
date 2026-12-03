"""Users, profiles, accounts, sessions, devices, settings."""
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from .exceptions import DuplicateUsernameError, InvalidCredentialsError, UserNotFoundError

if TYPE_CHECKING:
    from .notifications import Notification


@dataclass
class Interest:
    name: str
    category: str = "general"


@dataclass
class ContactInfo:
    email: str
    phone: str
    country: str
    city: str


@dataclass
class Credentials:
    email: str
    password_hash: str
    salt: str

    def verify(self, hashed_candidate: str) -> bool:
        return hashed_candidate == self.password_hash

    def change_password(self, new_hash: str, new_salt: str) -> None:
        if not new_hash:
            raise InvalidCredentialsError("empty password hash")
        self.password_hash = new_hash
        self.salt = new_salt


@dataclass
class PrivacySettings:
    profile_public: bool = True
    show_email: bool = False
    allow_messages_from_strangers: bool = True
    show_online_status: bool = True
    tag_approval_required: bool = False
    ad_personalization: bool = True


@dataclass
class Profile:
    bio: str = ""
    interests: list[Interest] = field(default_factory=list)
    avatar: object | None = None

    def add_interest(self, interest: Interest) -> None:
        if interest not in self.interests:
            self.interests.append(interest)

    def remove_interest(self, name: str) -> None:
        self.interests = [i for i in self.interests if i.name != name]

    def update_bio(self, new_bio: str) -> None:
        self.bio = new_bio.strip()


@dataclass
class Device:
    os_name: str
    os_version: str
    device_type: str
    model: str


@dataclass
class Session:
    session_id: str
    device: Device
    ip_address: str
    started_at: int
    active: bool = True

    def terminate(self) -> None:
        self.active = False

    def refresh(self, now: int) -> None:
        self.started_at = now


class Account:
    def __init__(self, credentials: Credentials):
        self.credentials = credentials
        self.sessions: list[Session] = []
        self.verified = False

    def login(self, session: Session) -> None:
        self.sessions.append(session)

    def logout(self, session_id: str) -> None:
        for s in self.sessions:
            if s.session_id == session_id:
                s.terminate()
                return

    def active_session_count(self) -> int:
        return sum(1 for s in self.sessions if s.active)


@dataclass
class VerificationRequest:
    username: str
    document_id: str
    submitted_at: int
    approved: bool = False

    def approve(self) -> None:
        self.approved = True

    def reject(self) -> None:
        self.approved = False


class User:
    """A registered user with profile, privacy and social graph."""

    def __init__(self, username: str, credentials: Credentials, contact: ContactInfo):
        self.username = username
        self.account = Account(credentials)
        self.contact = contact
        self.profile = Profile()
        self.privacy = PrivacySettings()
        self.friends: list[User] = []
        self.notifications: list[Notification] = []

    def add_friend(self, other: "User") -> None:
        if other is self:
            raise ValueError("cannot befriend yourself")
        if other in self.friends:
            from .exceptions import FriendshipAlreadyExistsError
            raise FriendshipAlreadyExistsError(self.username, other.username)
        self.friends.append(other)
        other.friends.append(self)

    def notify(self, notification: "Notification") -> None:
        self.notifications.append(notification)


class SocialGraphIndex:
    """Registry of users keyed by username."""

    def __init__(self) -> None:
        self._by_username: dict[str, User] = {}

    def register(self, user: User) -> None:
        if user.username in self._by_username:
            raise DuplicateUsernameError(user.username)
        self._by_username[user.username] = user

    def find(self, username: str) -> User:
        try:
            return self._by_username[username]
        except KeyError as exc:
            raise UserNotFoundError(username) from exc

    def all(self) -> list[User]:
        return list(self._by_username.values())
