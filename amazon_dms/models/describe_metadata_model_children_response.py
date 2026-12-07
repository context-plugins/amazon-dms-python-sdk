from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_model_reference import MetadataModelReference, MetadataModelReferenceDict


class DescribeMetadataModelChildrenResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that makes it possible to display the next page of metadata model children.
    If a marker is returned, there are more metadata model children available."""

    metadata_model_children: Optional[list[MetadataModelReference]] = Field(
        default=UNSET, alias="MetadataModelChildren"
    )
    """A list of child metadata models."""


class DescribeMetadataModelChildrenResponseDict(TypedDict):
    marker: NotRequired[str]
    metadata_model_children: NotRequired[list[MetadataModelReferenceDict]]
