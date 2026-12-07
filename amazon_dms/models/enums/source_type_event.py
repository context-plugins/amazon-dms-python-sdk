from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeEvent(str, Enum):
    """The type of DMS resource that generates events. Valid values: replication-instance | endpoint |
    replication-task"""

    REPLICATION_INSTANCE = "replication-instance"

    __str__ = str.__str__


SourceTypeEventOrStr: TypeAlias = Annotated[SourceTypeEvent | str, open_enum_validator(SourceTypeEvent)]
