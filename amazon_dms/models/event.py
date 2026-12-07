from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type_event import SourceTypeEventOrStr


class Event(SdkBaseModel):
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """The identifier of an event source."""

    source_type: Optional[SourceTypeEventOrStr] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates events. Valid values: replication-instance | endpoint |
    replication-task"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The event message."""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """The event categories available for the specified source type."""

    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """The date of the event."""


class EventDict(TypedDict):
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeEventOrStr]
    message: NotRequired[str]
    event_categories: NotRequired[list[str]]
    date: NotRequired[RFC3339DateTime]
