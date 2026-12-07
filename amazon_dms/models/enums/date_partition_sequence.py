from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatePartitionSequence(str, Enum):
    """Identifies the sequence of the date format to use during folder partitioning. The default value is YYYYMMDD. Use
    this parameter when DatePartitionedEnabled is set to true."""

    YYYYMMDD = "YYYYMMDD"
    YYYYMMDDHH = "YYYYMMDDHH"
    YYYYMM = "YYYYMM"
    MMYYYYDD = "MMYYYYDD"
    DDMMYYYY = "DDMMYYYY"

    __str__ = str.__str__


DatePartitionSequenceOrStr: TypeAlias = Annotated[
    DatePartitionSequence | str, open_enum_validator(DatePartitionSequence)
]
