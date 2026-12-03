"""Top-level SocialNetwork facade, search, recommendation."""
from dataclasses import dataclass, field
from .advertising import AdCampaign
from .content import Feed, Post, RankingStrategy
from .events import Event
from .social import Group
from .users import SocialGraphIndex, User

class SearchEngine:
    def __init__(self, users: SocialGraphIndex):
        self.users = users
        self.posts: list[Post] = []
        self.groups: list[Group] = []
    def index_post(self, post: Post) -> None: self.posts.append(post)
    def index_group(self, group: Group) -> None: self.groups.append(group)
    def find_users(self, prefix: str) -> list[User]: return [u for u in self.users.all() if u.username.startswith(prefix)]
    def find_posts_with(self, hashtag: str) -> list[Post]:
        tag = hashtag if hashtag.startswith("#") else f"#{hashtag}"
        return [p for p in self.posts if any(h.tag == tag for h in p.hashtags)]
    def find_groups(self, query: str) -> list[Group]: return [g for g in self.groups if query.lower() in g.name.lower()]

class RecommendationEngine:
    def __init__(self, strategy: RankingStrategy): self.strategy = strategy
    def recommend_for(self, user: User, candidate_posts: list[Post], limit: int = 10) -> list[Post]:
        friend_ids = {f.username for f in user.friends}
        relevant = [p for p in candidate_posts if p.author.username in friend_ids]
        return sorted(relevant, key=self.strategy.score, reverse=True)[:limit]
    def suggest_friends(self, user: User, all_users: list[User], limit: int = 5) -> list[User]:
        existing = set(user.friends) | {user}
        candidates = [u for u in all_users if u not in existing]
        return candidates[:limit]

@dataclass
class SocialNetwork:
    name: str
    users: SocialGraphIndex = field(default_factory=SocialGraphIndex)
    groups: list[Group] = field(default_factory=list)
    events: list[Event] = field(default_factory=list)
    campaigns: list[AdCampaign] = field(default_factory=list)
    search: SearchEngine = field(init=False)
    recommendations: RecommendationEngine = field(init=False)
    def __post_init__(self) -> None:
        self.search = SearchEngine(self.users)
        self.recommendations = RecommendationEngine(RankingStrategy("default"))
    def register(self, user: User) -> None: self.users.register(user)
    def create_group(self, name: str, owner: User) -> Group:
        g = Group(name, owner)
        self.groups.append(g)
        self.search.index_group(g)
        return g
    def schedule_event(self, event: Event) -> None: self.events.append(event)
    def launch_campaign(self, campaign: AdCampaign) -> None: self.campaigns.append(campaign)
    def feed_for(self, user: User) -> Feed:
        feed = Feed(user, self.recommendations.strategy)
        for friend in user.friends:
            for post in getattr(friend, "posts", []):
                feed.add(post)
        return feed