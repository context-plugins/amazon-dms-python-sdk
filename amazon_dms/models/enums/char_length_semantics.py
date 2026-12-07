from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CharLengthSemantics(str, Enum):
    """Specifies whether the length of a character column is in bytes or in characters. To indicate that the character
    column length is in characters, set this attribute to CHAR. Otherwise, the character column length is in bytes.
    Example: charLengthSemantics=CHAR;"""

    DEFAULT = "default"
    CHAR = "char"
    BYTE = "byte"

    __str__ = str.__str__


CharLengthSemanticsOrStr: TypeAlias = Annotated[CharLengthSemantics | str, open_enum_validator(CharLengthSemantics)]
