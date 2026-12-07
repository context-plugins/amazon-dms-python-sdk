from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsFromResourceMessage(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """An DMS resource from which you want to remove tag(s). The value for this parameter is an Amazon Resource Name
    (ARN)."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag key (name) of the tag to be removed."""


class RemoveTagsFromResourceMessageDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
