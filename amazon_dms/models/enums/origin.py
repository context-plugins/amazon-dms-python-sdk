from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Origin(str, Enum):
    """Specifies whether to retrieve metadata from the source or target tree. Valid values: SOURCE | TARGET"""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


OriginOrStr: TypeAlias = Annotated[Origin | str, open_enum_validator(Origin)]
