from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartMetadataModelCreationResponse(SdkBaseModel):
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """The identifier for the creation request."""


class StartMetadataModelCreationResponseDict(TypedDict):
    request_identifier: NotRequired[str]
