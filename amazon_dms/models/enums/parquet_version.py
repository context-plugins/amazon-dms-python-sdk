from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParquetVersion(str, Enum):
    """The version of the Apache Parquet format that you want to use: parquet_1_0 (the default) or parquet_2_0."""

    PARQUET_1_0 = "parquet-1-0"
    PARQUET_2_0 = "parquet-2-0"

    __str__ = str.__str__


ParquetVersionOrStr: TypeAlias = Annotated[ParquetVersion | str, open_enum_validator(ParquetVersion)]
