from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TlogAccessMode(str, Enum):
    """Indicates the mode used to fetch CDC data."""

    BACKUP_ONLY = "BackupOnly"
    PREFER_BACKUP = "PreferBackup"
    PREFER_TLOG = "PreferTlog"
    TLOG_ONLY = "TlogOnly"

    __str__ = str.__str__


TlogAccessModeOrStr: TypeAlias = Annotated[TlogAccessMode | str, open_enum_validator(TlogAccessMode)]
