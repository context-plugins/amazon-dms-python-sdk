from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToResourceMessage(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Identifies the DMS resource to which tags should be added. The value for this parameter is an Amazon Resource
    Name (ARN). For DMS, you can tag a replication instance, an endpoint, or a replication task."""

    tags: list[TagModel] = Field(alias="Tags")
    """One or more tags to be assigned to the resource."""


class AddTagsToResourceMessageDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
