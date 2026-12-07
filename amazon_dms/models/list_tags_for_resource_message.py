from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceMessage(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the DMS resource to list tags for. This returns a
    list of keys (names of tags) created for the resource and their associated tag values."""

    resource_arn_list: Optional[list[str]] = Field(default=UNSET, alias="ResourceArnList")
    """List of ARNs that identify multiple DMS resources that you want to list tags for. This returns a list of keys
    (tag names) and their associated tag values. It also returns each tag's associated ResourceArn value, which is the
    ARN of the resource for which each listed tag is created."""


class ListTagsForResourceMessageDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_arn_list: NotRequired[list[str]]
