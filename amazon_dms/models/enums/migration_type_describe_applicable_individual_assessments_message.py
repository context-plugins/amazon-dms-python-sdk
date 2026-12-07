from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MigrationTypeDescribeApplicableIndividualAssessmentsMessage(str, Enum):
    """Name of the migration type that each provided individual assessment must support."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr: TypeAlias = Annotated[
    MigrationTypeDescribeApplicableIndividualAssessmentsMessage | str,
    open_enum_validator(MigrationTypeDescribeApplicableIndividualAssessmentsMessage),
]
