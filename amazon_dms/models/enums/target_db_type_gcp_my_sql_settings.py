from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetDbTypeGcpMySqlSettings(str, Enum):
    """Specifies where to migrate source tables on the target, either to a single database or multiple databases.
    Example: targetDbType=MULTIPLE_DATABASES"""

    SPECIFIC_DATABASE = "specific-database"
    MULTIPLE_DATABASES = "multiple-databases"

    __str__ = str.__str__


TargetDbTypeGcpMySqlSettingsOrStr: TypeAlias = Annotated[
    TargetDbTypeGcpMySqlSettings | str, open_enum_validator(TargetDbTypeGcpMySqlSettings)
]
