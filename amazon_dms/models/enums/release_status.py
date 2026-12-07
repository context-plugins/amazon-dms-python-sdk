from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReleaseStatus(str, Enum):
    """The value returned when the specified EngineVersion of the replication instance is in Beta or test mode. This
    indicates some features might not work as expected. DMS supports the ReleaseStatus parameter in versions 3.1.4 and
    later."""

    BETA = "beta"
    PROD = "prod"

    __str__ = str.__str__


ReleaseStatusOrStr: TypeAlias = Annotated[ReleaseStatus | str, open_enum_validator(ReleaseStatus)]
