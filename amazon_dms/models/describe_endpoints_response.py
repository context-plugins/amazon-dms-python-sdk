from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class DescribeEndpointsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    endpoints: Optional[list[Endpoint]] = Field(default=UNSET, alias="Endpoints")
    """Endpoint description."""


class DescribeEndpointsResponseDict(TypedDict):
    marker: NotRequired[str]
    endpoints: NotRequired[list[EndpointDict]]
