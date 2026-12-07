from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportSqlDetails(SdkBaseModel):
    s3_object_key: Optional[str] = Field(default=UNSET, alias="S3ObjectKey")
    """The Amazon S3 URI of the object that contains the ZIP archive with exported DDL scripts."""

    object_url: Optional[str] = Field(default=UNSET, alias="ObjectURL")
    """The URL of the Amazon S3 object that contains the ZIP archive with exported DDL scripts."""


class ExportSqlDetailsDict(TypedDict):
    s3_object_key: NotRequired[str]
    object_url: NotRequired[str]
