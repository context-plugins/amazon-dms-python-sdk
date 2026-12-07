from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartMetadataModelImportResponse(SdkBaseModel):
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """The identifier for the import request."""


class StartMetadataModelImportResponseDict(TypedDict):
    request_identifier: NotRequired[str]
