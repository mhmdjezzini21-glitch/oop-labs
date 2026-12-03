"""All custom domain exceptions for the social network."""


class SocialNetworkError(Exception):
    """Base class for all domain exceptions."""


class UserNotFoundError(SocialNetworkError):
    def __init__(self, username: str):
        super().__init__(f"User not found: {username}")


class DuplicateUsernameError(SocialNetworkError):
    def __init__(self, username: str):
        super().__init__(f"Username already taken: {username}")


class InvalidCredentialsError(SocialNetworkError):
    pass


class InvalidPostContentError(SocialNetworkError):
    pass


class CommentNotFoundError(SocialNetworkError):
    def __init__(self, comment_id: int):
        super().__init__(f"Comment not found: {comment_id}")


class FriendshipAlreadyExistsError(SocialNetworkError):
    def __init__(self, a: str, b: str):
        super().__init__(f"Friendship already exists: {a} <-> {b}")


class FriendRequestPendingError(SocialNetworkError):
    pass


class GroupMembershipError(SocialNetworkError):
    pass


class ChatAccessDeniedError(SocialNetworkError):
    pass


class ModerationActionError(SocialNetworkError):
    pass


class AdCampaignBudgetExceededError(SocialNetworkError):
    pass


class MediaFormatNotSupportedError(SocialNetworkError):
    pass
