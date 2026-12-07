from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceType(str, Enum):
    """The type of DMS resource that generates events. Valid values: replication-instance | replication-task"""

    REPLICATION_INSTANCE = "replication-instance"

    __str__ = str.__str__


SourceTypeOrStr: TypeAlias = Annotated[SourceType | str, open_enum_validator(SourceType)]
