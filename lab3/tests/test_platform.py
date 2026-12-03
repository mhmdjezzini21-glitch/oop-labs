from social_network.domain.platform import SocialNetwork
from social_network.domain.users import User, Credentials, ContactInfo
from social_network.domain.content import Post


def make_user(name: str) -> User:
    creds = Credentials(email=f"{name}@test.com", password_hash="h", salt="s")
    contact = ContactInfo(email="e", phone="p", country="c", city="c")
    return User(name, creds, contact)


def test_platform_registration_and_search():
    network = SocialNetwork("MyNet")
    alice = make_user("alice")
    network.register(alice)
    
    # Test search user
    results = network.search.find_users("ali")
    assert alice in results


def test_platform_group_creation():
    network = SocialNetwork("MyNet")
    alice = make_user("alice")
    network.register(alice)
    
    network.create_group("Test Group", alice)
    assert len(network.groups) == 1
    assert len(network.search.find_groups("Test")) == 1