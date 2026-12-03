import pytest
from social_network.domain.users import (
    User, Credentials, ContactInfo, Interest, Session, Device, SocialGraphIndex
)
from social_network.domain.exceptions import (
    DuplicateUsernameError, UserNotFoundError, FriendshipAlreadyExistsError
)


def make_user(name: str) -> User:
    creds = Credentials(email=f"{name}@test.com", password_hash="hash", salt="salt")
    contact = ContactInfo(email=f"{name}@test.com", phone="123", country="US", city="NY")
    return User(name, creds, contact)


def test_credentials_verify():
    creds = Credentials("a@b.com", "myhash", "mysalt")
    assert creds.verify("myhash") is True
    assert creds.verify("wrong") is False


def test_credentials_change_password():
    creds = Credentials("a@b.com", "old", "salt")
    creds.change_password("new", "salt2")
    assert creds.password_hash == "new"


def test_profile_management():
    user = make_user("alice")
    user.profile.update_bio("Hello world")
    assert user.profile.bio == "Hello world"

    interest = Interest("coding", "tech")
    user.profile.add_interest(interest)
    assert interest in user.profile.interests

    user.profile.remove_interest("coding")
    assert len(user.profile.interests) == 0


def test_account_sessions():
    user = make_user("bob")
    device = Device("Linux", "6.0", "PC", "Custom")
    session = Session("s1", device, "127.0.0.1", 100)

    user.account.login(session)
    assert user.account.active_session_count() == 1

    user.account.logout("s1")
    assert user.account.active_session_count() == 0


def test_user_friendship():
    alice = make_user("alice")
    bob = make_user("bob")

    alice.add_friend(bob)
    assert bob in alice.friends
    assert alice in bob.friends

    with pytest.raises(FriendshipAlreadyExistsError):
        alice.add_friend(bob)


def test_social_graph_index():
    index = SocialGraphIndex()
    alice = make_user("alice")
    
    index.register(alice)
    assert index.find("alice") is alice

    with pytest.raises(DuplicateUsernameError):
        index.register(make_user("alice"))

    with pytest.raises(UserNotFoundError):
        index.find("charlie")