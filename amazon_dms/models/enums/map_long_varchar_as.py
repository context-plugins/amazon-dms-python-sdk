from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MapLongVarcharAs(str, Enum):
    """Sets what datatype to map LONG values as. The default value is wstring."""

    WSTRING = "wstring"
    CLOB = "clob"
    NCLOB = "nclob"

    __str__ = str.__str__


MapLongVarcharAsOrStr: TypeAlias = Annotated[MapLongVarcharAs | str, open_enum_validator(MapLongVarcharAs)]
