from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSchemasResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    schemas: Optional[list[str]] = Field(default=UNSET, alias="Schemas")
    """The described schema."""


class DescribeSchemasResponseDict(TypedDict):
    marker: NotRequired[str]
    schemas: NotRequired[list[str]]
