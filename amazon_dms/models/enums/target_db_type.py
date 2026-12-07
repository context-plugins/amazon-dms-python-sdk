from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetDbType(str, Enum):
    """Specifies where to migrate source tables on the target, either to a single database or multiple databases. If you
    specify SPECIFIC_DATABASE, specify the database name using the DatabaseName parameter of the Endpoint object.
    Example: targetDbType=MULTIPLE_DATABASES"""

    SPECIFIC_DATABASE = "specific-database"
    MULTIPLE_DATABASES = "multiple-databases"

    __str__ = str.__str__


TargetDbTypeOrStr: TypeAlias = Annotated[TargetDbType | str, open_enum_validator(TargetDbType)]
