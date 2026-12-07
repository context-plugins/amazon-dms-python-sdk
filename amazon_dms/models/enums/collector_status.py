from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CollectorStatus(str, Enum):
    """The status of the Fleet Advisor collector."""

    UNREGISTERED = "UNREGISTERED"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


CollectorStatusOrStr: TypeAlias = Annotated[CollectorStatus | str, open_enum_validator(CollectorStatus)]
