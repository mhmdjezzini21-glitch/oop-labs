"""Chats, messages, participants, statuses."""
from dataclasses import dataclass
from .exceptions import ChatAccessDeniedError
from .users import User

@dataclass
class ChatParticipant:
    user: User
    chat: "Chat"
    muted: bool = False
    def mute(self) -> None: self.muted = True
    def unmute(self) -> None: self.muted = False

@dataclass
class MessageStatus:
    message_id: int
    delivered: bool = False
    read: bool = False
    def mark_delivered(self) -> None: self.delivered = True
    def mark_read(self) -> None: self.read = True

@dataclass
class Message:
    message_id: int
    sender: User
    chat: "Chat"
    text: str
    created_at: int
    attachment: object | None = None
    def edit(self, new_text: str) -> None: self.text = new_text

class Chat:
    def __init__(self, chat_id: int, name: str = ""):
        self.chat_id = chat_id
        self.name = name
        self.participants: list[ChatParticipant] = []
        self.messages: list[Message] = []
    def add_participant(self, user: User) -> ChatParticipant:
        p = ChatParticipant(user, self)
        self.participants.append(p)
        return p
    def ensure_member(self, user: User) -> None:
        if not any(p.user is user for p in self.participants):
            raise ChatAccessDeniedError(f"{user.username} not in chat {self.chat_id}")
    def post(self, message: Message) -> None:
        self.ensure_member(message.sender)
        self.messages.append(message)
    def history(self) -> list[Message]:
        return list(self.messages)

class Conversation:
    def __init__(self, chat: Chat):
        self.chat = chat
        self.last_read_by: dict[int, int] = {}
    def mark_read(self, user: User, message_id: int) -> None:
        self.last_read_by[user.username] = message_id
    def unread_for(self, user: User) -> list[Message]:
        last = self.last_read_by.get(user.username, -1)
        return [m for m in self.chat.messages if m.message_id > last]