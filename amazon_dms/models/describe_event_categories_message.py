from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeEventCategoriesMessage(SdkBaseModel):
    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates events. Valid values: replication-instance | replication-task"""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to the event categories."""


class DescribeEventCategoriesMessageDict(TypedDict):
    source_type: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
