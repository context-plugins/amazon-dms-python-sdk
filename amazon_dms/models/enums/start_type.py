from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StartType(str, Enum):
    """Specifies the start type for the data migration. Valid values include start-replication, reload-target, and
    resume-processing."""

    RELOAD_TARGET = "reload-target"
    RESUME_PROCESSING = "resume-processing"
    START_REPLICATION = "start-replication"

    __str__ = str.__str__


StartTypeOrStr: TypeAlias = Annotated[StartType | str, open_enum_validator(StartType)]
