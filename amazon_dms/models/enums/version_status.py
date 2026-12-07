from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VersionStatus(str, Enum):
    """Whether the collector version is up to date."""

    UP_TO_DATE = "UP_TO_DATE"
    OUTDATED = "OUTDATED"
    UNSUPPORTED = "UNSUPPORTED"

    __str__ = str.__str__


VersionStatusOrStr: TypeAlias = Annotated[VersionStatus | str, open_enum_validator(VersionStatus)]
