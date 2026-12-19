"""ORM model registry — import every model so ``Base.metadata.create_all``
discovers all tables."""

from app.models.application import JobApplication
from app.models.chat import ChatMessage
from app.models.job import Job
from app.models.recommendation import Recommendation
from app.models.resume import Resume
from app.models.token_blacklist import TokenBlacklist
from app.models.user import User

__all__ = [
    "ChatMessage",
    "Job",
    "JobApplication",
    "Recommendation",
    "Resume",
    "TokenBlacklist",
    "User",
]
