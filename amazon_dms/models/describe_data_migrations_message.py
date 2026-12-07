from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeDataMigrationsMessage(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to the data migrations."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    without_settings: Optional[bool] = Field(default=UNSET, alias="WithoutSettings")
    """An option to set to avoid returning information about settings. Use this to reduce overhead when setting
    information is too large. To use this option, choose true; otherwise, choose false (the default)."""

    without_statistics: Optional[bool] = Field(default=UNSET, alias="WithoutStatistics")
    """An option to set to avoid returning information about statistics. Use this to reduce overhead when statistics
    information is too large. To use this option, choose true; otherwise, choose false (the default)."""


class DescribeDataMigrationsMessageDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    without_settings: NotRequired[bool]
    without_statistics: NotRequired[bool]
