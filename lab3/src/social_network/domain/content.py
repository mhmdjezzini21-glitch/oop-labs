"""Posts, comments, reactions, hashtags, feed."""
from dataclasses import dataclass, field

from .exceptions import CommentNotFoundError, InvalidPostContentError
from .users import User

MAX_POST_LENGTH = 5000


@dataclass
class Reaction:
    user: User
    kind: str  # "like", "love", "haha", ...

    def change_kind(self, new_kind: str) -> None:
        self.kind = new_kind


@dataclass
class Hashtag:
    tag: str

    def __post_init__(self) -> None:
        if not self.tag.startswith("#"):
            self.tag = "#" + self.tag


@dataclass
class Comment:
    comment_id: int
    author: User
    text: str
    created_at: int
    reactions: list[Reaction] = field(default_factory=list)

    def edit(self, new_text: str) -> None:
        if not new_text.strip():
            raise InvalidPostContentError("empty comment")
        self.text = new_text

    def react(self, reaction: Reaction) -> None:
        self.reactions.append(reaction)


class Post:
    def __init__(self, post_id: int, author: User, text: str, created_at: int):
        self.post_id = post_id
        self.author = author
        self.text = self._validate(text)
        self.created_at = created_at
        self.comments: list[Comment] = []
        self.reactions: list[Reaction] = []
        self.hashtags: list[Hashtag] = []
        self.media: list = []

    @staticmethod
    def _validate(text: str) -> str:
        if not text.strip():
            raise InvalidPostContentError("post text is empty")
        if len(text) > MAX_POST_LENGTH:
            raise InvalidPostContentError("post text too long")
        return text

    def add_comment(self, comment: Comment) -> None:
        self.comments.append(comment)

    def remove_comment(self, comment_id: int) -> None:
        for i, c in enumerate(self.comments):
            if c.comment_id == comment_id:
                del self.comments[i]
                return
        raise CommentNotFoundError(comment_id)

    def react(self, reaction: Reaction) -> None:
        self.reactions.append(reaction)

    def attach_media(self, media) -> None:
        self.media.append(media)

    def attach_hashtag(self, tag: Hashtag) -> None:
        if tag not in self.hashtags:
            self.hashtags.append(tag)


@dataclass
class Story:
    author: User
    media: object
    created_at: int
    expires_at: int
    viewers: list[User] = field(default_factory=list)

    def view(self, user: User) -> None:
        if user not in self.viewers:
            self.viewers.append(user)

    def is_expired(self, now: int) -> bool:
        return now >= self.expires_at


@dataclass
class RankingStrategy:
    name: str
    weight_reactions: float = 1.0
    weight_comments: float = 2.0

    def score(self, post: Post) -> float:
        return (self.weight_reactions * len(post.reactions)
                + self.weight_comments * len(post.comments))


@dataclass
class Feed:
    user: User
    strategy: RankingStrategy
    posts: list[Post] = field(default_factory=list)

    def add(self, post: Post) -> None:
        self.posts.append(post)

    def ranked(self) -> list[Post]:
        return sorted(self.posts, key=self.strategy.score, reverse=True)
