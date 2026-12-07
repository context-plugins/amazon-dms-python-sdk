from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginStartMetadataModelExportAsScriptMessage(str, Enum):
    """Specifies the metadata tree to export from."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


OriginStartMetadataModelExportAsScriptMessageOrStr: TypeAlias = Annotated[
    OriginStartMetadataModelExportAsScriptMessage | str,
    open_enum_validator(OriginStartMetadataModelExportAsScriptMessage),
]
