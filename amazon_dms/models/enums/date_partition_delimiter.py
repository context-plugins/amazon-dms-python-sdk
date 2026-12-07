from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatePartitionDelimiter(str, Enum):
    """Specifies a date separating delimiter to use during folder partitioning. The default value is SLASH. Use this
    parameter when DatePartitionedEnabled is set to true."""

    SLASH = "SLASH"
    UNDERSCORE = "UNDERSCORE"
    DASH = "DASH"
    NONE = "NONE"

    __str__ = str.__str__


DatePartitionDelimiterOrStr: TypeAlias = Annotated[
    DatePartitionDelimiter | str, open_enum_validator(DatePartitionDelimiter)
]
