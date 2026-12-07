from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type import SourceTypeOrStr
from .filter import Filter, FilterDict


class DescribeEventsMessage(SdkBaseModel):
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """The identifier of an event source."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates events. Valid values: replication-instance | replication-task"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start time for the events to be listed."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end time for the events to be listed."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the events to be listed."""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """A list of event categories for the source type that you've chosen."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to events. The only valid filter is replication-instance-id."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeEventsMessageDict(TypedDict):
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    event_categories: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
