import pytest
from social_network.domain.advertising import AdCampaign, Ad, AdTargeting
from social_network.domain.events import Event
from social_network.domain.exceptions import AdCampaignBudgetExceededError
from social_network.domain.users import User, Credentials, ContactInfo
from social_network.domain.content import Story, Post, Hashtag
from social_network.domain.platform import RecommendationEngine, RankingStrategy

def make_user(name: str) -> User:
    creds = Credentials(email=f"{name}@test.com", password_hash="h", salt="s")
    contact = ContactInfo(email="e", phone="p", country="US", city="NY")
    return User(name, creds, contact)

def test_advertising_campaign():
    targeting = AdTargeting(countries=["US"])
    user = make_user("alice")
    assert targeting.matches(user) is True
    
    campaign = AdCampaign("Summer Sale", budget=100.0, targeting=targeting)
    campaign.charge(50.0)
    assert campaign.remaining() == 50.0
    
    with pytest.raises(AdCampaignBudgetExceededError):
        campaign.charge(60.0)
        
    ad = Ad(1, "Buy now", "http://url.com", campaign)
    ad.record_impression()
    ad.record_click()
    assert ad.impressions == 1
    assert ad.clicks == 1

def test_events():
    owner = make_user("owner")
    event = Event("Party", owner, "NYC", 1000, capacity=2)
    
    user1 = make_user("u1")
    user2 = make_user("u2")
    user3 = make_user("u3")
    
    inv1 = event.invite(user1)
    inv1.accept()
    assert user1 in event.attendees
    
    inv2 = event.invite(user2)
    inv2.decline()
    
    inv3 = event.invite(user3)
    inv3.accept()
    assert event.is_full() is True
    
    event.cancel()
    assert len(event.attendees) == 0

def test_story():
    user = make_user("tester")
    story = Story(user, "media_url", 100, 200)
    
    story.view(user)
    assert user in story.viewers
    assert story.is_expired(250) is True

def test_post_media():
    user = make_user("tester2")
    post = Post(99, user, "Testing attachments", 100)
    
    post.attach_media("image.png")
    post.attach_hashtag(Hashtag("python"))
    assert len(post.media) == 1
    assert len(post.hashtags) == 1

def test_recommendations():
    user = make_user("bob")
    friend = make_user("charlie")
    user.add_friend(friend)
    
    engine = RecommendationEngine(RankingStrategy("default"))
    
    suggestions = engine.suggest_friends(user, [user, friend, make_user("dave")])
    assert len(suggestions) == 1
    assert suggestions[0].username == "dave"
    
    post = Post(1, friend, "Look at this", 100)
    feed = engine.recommend_for(user, [post])
    assert post in feed