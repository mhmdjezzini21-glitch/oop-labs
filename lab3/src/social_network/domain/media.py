"""Photo, video, album, media library."""
from dataclasses import dataclass, field
from .exceptions import MediaFormatNotSupportedError

SUPPORTED_IMAGE = {"jpg", "jpeg", "png", "webp"}
SUPPORTED_VIDEO = {"mp4", "mov", "webm"}

@dataclass
class Media:
    media_id: int
    url: str
    size_bytes: int
    format: str
    def validate(self, allowed: set[str]) -> None:
        if self.format.lower() not in allowed:
            raise MediaFormatNotSupportedError(f"unsupported: {self.format}")

@dataclass
class Photo(Media):
    width: int = 0
    height: int = 0
    def validate_photo(self) -> None: self.validate(SUPPORTED_IMAGE)

@dataclass
class Video(Media):
    duration_seconds: int = 0
    def validate_video(self) -> None: self.validate(SUPPORTED_VIDEO)

@dataclass
class Album:
    name: str
    owner_id: int
    photos: list[Photo] = field(default_factory=list)
    is_public: bool = True
    def add(self, photo: Photo) -> None: self.photos.append(photo)
    def remove(self, media_id: int) -> None: self.photos = [p for p in self.photos if p.media_id != media_id]

@dataclass
class MediaLibrary:
    owner_id: int
    items: list[Media] = field(default_factory=list)
    def add(self, media: Media) -> None: self.items.append(media)
    def total_size(self) -> int: return sum(m.size_bytes for m in self.items)