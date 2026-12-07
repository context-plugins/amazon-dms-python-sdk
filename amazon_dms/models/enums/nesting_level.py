from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestingLevel(str, Enum):
    """Specifies either document or table mode. Default value is "none". Specify "none" to use document mode. Specify
    "one" to use table mode."""

    NONE = "none"
    ONE = "one"

    __str__ = str.__str__


NestingLevelOrStr: TypeAlias = Annotated[NestingLevel | str, open_enum_validator(NestingLevel)]
