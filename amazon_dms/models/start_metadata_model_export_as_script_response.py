from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartMetadataModelExportAsScriptResponse(SdkBaseModel):
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """The identifier for the export request."""


class StartMetadataModelExportAsScriptResponseDict(TypedDict):
    request_identifier: NotRequired[str]
