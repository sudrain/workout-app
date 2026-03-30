from sqlalchemy.orm import declarative_base

Base = declarative_base()

from .user import User  # noqa: E402
from .exercise import Exercise  # noqa: E402
from .workout import Workout  # noqa: E402
from .set import Set  # noqa: E402
