from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatabaseMode(str, Enum):
    """Specifies the default behavior of the replication's handling of PostgreSQL- compatible endpoints that require
    some additional configuration, such as Babelfish endpoints."""

    DEFAULT = "default"
    BABELFISH = "babelfish"

    __str__ = str.__str__


DatabaseModeOrStr: TypeAlias = Annotated[DatabaseMode | str, open_enum_validator(DatabaseMode)]
