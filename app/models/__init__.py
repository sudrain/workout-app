from sqlalchemy.orm import declarative_base

Base = declarative_base()

from .user import User  # noqa: E402, F401
from .exercise import Exercise  # noqa: E402, F401
from .workout import Workout  # noqa: E402, F401
from .set import Set  # noqa: E402, F401
