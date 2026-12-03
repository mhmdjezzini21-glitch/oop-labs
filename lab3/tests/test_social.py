import pytest
from social_network.domain.social import FriendRequest, Group, GroupRole, Community, Page
from social_network.domain.exceptions import FriendRequestPendingError, GroupMembershipError
from social_network.domain.users import User, Credentials, ContactInfo


def make_user(name: str) -> User:
    creds = Credentials(email=f"{name}@test.com", password_hash="h", salt="s")
    contact = ContactInfo(email="e", phone="p", country="c", city="c")
    return User(name, creds, contact)


def test_friend_request_flow():
    alice = make_user("alice")
    bob = make_user("bob")
    
    req = FriendRequest(alice, bob, 100)
    req.accept()
    assert bob in alice.friends

    req2 = FriendRequest(bob, alice, 101)
    req2.decline()
    with pytest.raises(FriendRequestPendingError):
        req2.accept()


def test_group_management():
    owner = make_user("owner")
    group = Group("Python Devs", owner)
    role = GroupRole("admin", can_moderate=True)
    
    member = group.add_member(owner, role)
    assert group.member_count() == 1
    assert "moderate" in role.describe()

    with pytest.raises(GroupMembershipError):
        group.add_member(owner, role)

    member.leave()
    assert group.member_count() == 0


def test_community():
    owner = make_user("owner")
    group = Group("G1", owner)
    page = Page("P1", "Tech", owner)
    
    comm = Community("Super Comm")
    comm.add_group(group)
    comm.add_page(page)
    
    assert group in comm.groups
    assert page in comm.pages