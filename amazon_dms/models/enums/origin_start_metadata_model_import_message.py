from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginStartMetadataModelImportMessage(str, Enum):
    """Specifies the metadata tree to import into. You cannot import from a virtual target data provider."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


OriginStartMetadataModelImportMessageOrStr: TypeAlias = Annotated[
    OriginStartMetadataModelImportMessage | str, open_enum_validator(OriginStartMetadataModelImportMessage)
]
