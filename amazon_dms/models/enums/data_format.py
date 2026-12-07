from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataFormat(str, Enum):
    """The format of the data that you want to use for output. You can choose one of the following: csv : This is a
    row-based file format with comma-separated values (.csv). parquet : Apache Parquet (.parquet) is a columnar storage
    file format that features efficient compression and provides faster query response."""

    CSV = "csv"
    PARQUET = "parquet"

    __str__ = str.__str__


DataFormatOrStr: TypeAlias = Annotated[DataFormat | str, open_enum_validator(DataFormat)]
