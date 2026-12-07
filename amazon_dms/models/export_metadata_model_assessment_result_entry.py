from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportMetadataModelAssessmentResultEntry(SdkBaseModel):
    s3_object_key: Optional[str] = Field(default=UNSET, alias="S3ObjectKey")
    """The object key for the object containing the exported metadata model assessment."""

    object_url: Optional[str] = Field(default=UNSET, alias="ObjectURL")
    """The URL for the object containing the exported metadata model assessment."""


class ExportMetadataModelAssessmentResultEntryDict(TypedDict):
    s3_object_key: NotRequired[str]
    object_url: NotRequired[str]
