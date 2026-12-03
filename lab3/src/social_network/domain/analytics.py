"""Metrics, user activity log, trend, dashboard."""
from dataclasses import dataclass, field
from .users import User

@dataclass
class Metric:
    name: str
    value: float
    unit: str = "count"
    timestamp: int = 0
    def update(self, new_value: float) -> None: self.value = new_value

@dataclass
class UserActivityLog:
    user: User
    events: list[tuple[int, str]] = field(default_factory=list)
    def log(self, at: int, what: str) -> None: self.events.append((at, what))
    def count_of(self, prefix: str) -> int: return sum(1 for _, e in self.events if e.startswith(prefix))

@dataclass
class Trend:
    hashtag: str
    score: float
    window_hours: int
    def boost(self, delta: float) -> None: self.score += delta

class AnalyticsDashboard:
    def __init__(self) -> None:
        self.metrics: list[Metric] = []
        self.trends: list[Trend] = []
    def add_metric(self, metric: Metric) -> None: self.metrics.append(metric)
    def add_trend(self, trend: Trend) -> None: self.trends.append(trend)
    def top_trends(self, limit: int = 10) -> list[Trend]: return sorted(self.trends, key=lambda t: t.score, reverse=True)[:limit]
    def metric_by_name(self, name: str) -> Metric | None:
        for m in self.metrics:
            if m.name == name: return m
        return None