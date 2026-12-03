import pytest
from social_network.domain.content import Post, Comment, Reaction, Hashtag, Feed, RankingStrategy
from social_network.domain.exceptions import InvalidPostContentError, CommentNotFoundError
from social_network.domain.users import User, Credentials, ContactInfo


def make_user(name: str) -> User:
    creds = Credentials(email=f"{name}@test.com", password_hash="h", salt="s")
    contact = ContactInfo(email="e", phone="p", country="c", city="c")
    return User(name, creds, contact)


def test_post_validation():
    user = make_user("alice")
    with pytest.raises(InvalidPostContentError):
        Post(1, user, "   ", 100)


def test_post_comments_and_reactions():
    user = make_user("alice")
    post = Post(1, user, "Hello #world", 100)
    
    comment = Comment(1, user, "Nice!", 101)
    post.add_comment(comment)
    assert len(post.comments) == 1

    post.remove_comment(1)
    assert len(post.comments) == 0

    with pytest.raises(CommentNotFoundError):
        post.remove_comment(99)

    reaction = Reaction(user, "like")
    post.react(reaction)
    assert len(post.reactions) == 1


def test_hashtag_auto_prefix():
    tag = Hashtag("python")
    assert tag.tag == "#python"
    
    tag2 = Hashtag("#already")
    assert tag2.tag == "#already"


def test_feed_ranking():
    user = make_user("alice")
    strategy = RankingStrategy("test", weight_reactions=1, weight_comments=5)
    feed = Feed(user, strategy)
    
    p1 = Post(1, user, "Post 1", 100)
    p2 = Post(2, user, "Post 2", 100)
    
    # p2 has more interactions, so it should rank first
    p1.react(Reaction(user, "like"))
    p2.add_comment(Comment(1, user, "Hi", 100))
    p2.add_comment(Comment(2, user, "Hi", 100))
    
    feed.add(p1)
    feed.add(p2)
    
    ranked = feed.ranked()
    assert ranked[0].post_id == 2