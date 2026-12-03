"""Ads, campaigns, targeting."""
from dataclasses import dataclass, field
from .exceptions import AdCampaignBudgetExceededError
from .users import User

@dataclass
class AdTargeting:
    min_age: int = 0
    max_age: int = 99
    countries: list[str] = field(default_factory=list)
    interests: list[str] = field(default_factory=list)
    def matches(self, user: User) -> bool:
        if self.countries and user.contact.country not in self.countries: return False
        user_interests = {i.name for i in user.profile.interests}
        if self.interests and not (user_interests & set(self.interests)): return False
        return True

@dataclass
class Ad:
    ad_id: int
    text: str
    target_url: str
    campaign: "AdCampaign"
    impressions: int = 0
    clicks: int = 0
    def record_impression(self) -> None: self.impressions += 1
    def record_click(self) -> None: self.clicks += 1

class AdCampaign:
    def __init__(self, name: str, budget: float, targeting: AdTargeting):
        self.name = name
        self.budget = budget
        self.spent = 0.0
        self.targeting = targeting
        self.ads: list[Ad] = []
    def add_ad(self, ad: Ad) -> None:
        ad.campaign = self
        self.ads.append(ad)
    def charge(self, amount: float) -> None:
        if self.spent + amount > self.budget: raise AdCampaignBudgetExceededError(f"{self.name}: budget {self.budget}")
        self.spent += amount
    def remaining(self) -> float: return self.budget - self.spent