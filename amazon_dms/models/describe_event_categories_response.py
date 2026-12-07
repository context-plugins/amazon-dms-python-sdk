from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_category_group import EventCategoryGroup, EventCategoryGroupDict


class DescribeEventCategoriesResponse(SdkBaseModel):
    event_category_group_list: Optional[list[EventCategoryGroup]] = Field(default=UNSET, alias="EventCategoryGroupList")
    """A list of event categories."""


class DescribeEventCategoriesResponseDict(TypedDict):
    event_category_group_list: NotRequired[list[EventCategoryGroupDict]]
