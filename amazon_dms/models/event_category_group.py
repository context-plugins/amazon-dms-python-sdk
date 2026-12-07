from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventCategoryGroup(SdkBaseModel):
    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates events. Valid values: replication-instance | replication-server |
    security-group | replication-task"""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """A list of event categories from a source type that you've chosen."""


class EventCategoryGroupDict(TypedDict):
    source_type: NotRequired[str]
    event_categories: NotRequired[list[str]]
