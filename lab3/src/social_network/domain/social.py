"""Friendships, follows, groups, pages, communities."""
from dataclasses import dataclass, field

from .exceptions import FriendRequestPendingError, GroupMembershipError
from .users import User


@dataclass
class Friendship:
    a: User
    b: User
    created_at: int
    mutual: bool = True

    def dissolve(self) -> None:
        for owner, friend in ((self.a, self.b), (self.b, self.a)):
            if friend in owner.friends:
                owner.friends.remove(friend)


class FriendRequest:
    def __init__(self, sender: User, receiver: User, created_at: int):
        self.sender = sender
        self.receiver = receiver
        self.created_at = created_at
        self.accepted = False
        self.declined = False

    def accept(self) -> Friendship:
        if self.declined:
            raise FriendRequestPendingError("cannot accept a declined request")
        self.accepted = True
        self.sender.add_friend(self.receiver)
        return Friendship(self.sender, self.receiver, self.created_at)

    def decline(self) -> None:
        self.declined = True


@dataclass
class Follow:
    follower: User
    followed: User
    since: int


@dataclass
class Block:
    blocker: User
    blocked: User
    reason: str = ""


@dataclass
class GroupRole:
    name: str
    can_post: bool = True
    can_moderate: bool = False

    def describe(self) -> str:
        flags = []
        if self.can_post:
            flags.append("post")
        if self.can_moderate:
            flags.append("moderate")
        return f"{self.name} [{', '.join(flags)}]"


@dataclass
class GroupMember:
    user: User
    group: "Group"
    role: GroupRole

    def leave(self) -> None:
        self.group.remove_member(self.user)


class Group:
    def __init__(self, name: str, owner: User, privacy: str = "public"):
        self.name = name
        self.owner = owner
        self.privacy = privacy
        self.members: list[GroupMember] = []
        self.posts: list = []

    def add_member(self, user: User, role: GroupRole) -> GroupMember:
        if any(m.user is user for m in self.members):
            raise GroupMembershipError(f"{user.username} already in group {self.name}")
        member = GroupMember(user, self, role)
        self.members.append(member)
        return member

    def remove_member(self, user: User) -> None:
        self.members = [m for m in self.members if m.user is not user]

    def post(self, post) -> None:
        self.posts.append(post)

    def member_count(self) -> int:
        return len(self.members)


@dataclass
class PageAdmin:
    page: "Page"
    user: User
    permissions: list[str] = field(default_factory=list)

    def has(self, permission: str) -> bool:
        return permission in self.permissions


class Page:
    def __init__(self, name: str, category: str, owner: User):
        self.name = name
        self.category = category
        self.owner = owner
        self.admins: list[PageAdmin] = []
        self.posts: list = []

    def add_admin(self, user: User, permissions: list[str]) -> PageAdmin:
        admin = PageAdmin(self, user, permissions)
        self.admins.append(admin)
        return admin

    def publish(self, post) -> None:
        self.posts.append(post)


@dataclass
class Community:
    name: str
    groups: list[Group] = field(default_factory=list)
    pages: list[Page] = field(default_factory=list)

    def add_group(self, group: Group) -> None:
        if group not in self.groups:
            self.groups.append(group)

    def add_page(self, page: Page) -> None:
        if page not in self.pages:
            self.pages.append(page)
