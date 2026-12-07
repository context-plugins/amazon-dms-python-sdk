from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageFormat(str, Enum):
    """The output format for the records created on the endpoint. The message format is JSON (default) or
    JSON_UNFORMATTED (a single line with no tab)."""

    JSON = "json"
    JSON_UNFORMATTED = "json-unformatted"

    __str__ = str.__str__


MessageFormatOrStr: TypeAlias = Annotated[MessageFormat | str, open_enum_validator(MessageFormat)]
