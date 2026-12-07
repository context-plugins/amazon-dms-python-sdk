from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionType(str, Enum):
    """An optional parameter to use GZIP to compress the target files. Set to GZIP to compress the target files. Either
    set this parameter to NONE (the default) or don't use it to leave the files uncompressed. This parameter applies to
    both .csv and .parquet file formats."""

    NONE = "none"
    GZIP = "gzip"

    __str__ = str.__str__


CompressionTypeOrStr: TypeAlias = Annotated[CompressionType | str, open_enum_validator(CompressionType)]
