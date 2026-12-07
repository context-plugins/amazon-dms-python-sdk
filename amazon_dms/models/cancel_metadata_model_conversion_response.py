from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_conversion_request import SchemaConversionRequest, SchemaConversionRequestDict


class CancelMetadataModelConversionResponse(SdkBaseModel):
    request: Optional[SchemaConversionRequest] = Field(default=UNSET, alias="Request")


class CancelMetadataModelConversionResponseDict(TypedDict):
    request: NotRequired[SchemaConversionRequestDict]
