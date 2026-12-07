from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_conversion_request import SchemaConversionRequest, SchemaConversionRequestDict


class CancelMetadataModelCreationResponse(SdkBaseModel):
    request: Optional[SchemaConversionRequest] = Field(default=UNSET, alias="Request")


class CancelMetadataModelCreationResponseDict(TypedDict):
    request: NotRequired[SchemaConversionRequestDict]
