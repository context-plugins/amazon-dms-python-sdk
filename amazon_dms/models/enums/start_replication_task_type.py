from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StartReplicationTaskType(str, Enum):
    """The type of replication task to start. start-replication is the only valid action that can be used for the first
    time a task with the migration type of full-loadfull-load, full-load-and-cdc or cdc is run. Any other action used
    for the first time on a given task, such as resume-processing and reload-target will result in data errors. You can
    also use ReloadTables to reload specific tables that failed during migration instead of restarting the task. For a
    full-load task, the resume-processing option will reload any tables that were partially loaded or not yet loaded
    during the full load phase. F"""

    START_REPLICATION = "start-replication"
    RESUME_PROCESSING = "resume-processing"
    RELOAD_TARGET = "reload-target"

    __str__ = str.__str__


StartReplicationTaskTypeOrStr: TypeAlias = Annotated[
    StartReplicationTaskType | str, open_enum_validator(StartReplicationTaskType)
]
