from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .supported_endpoint_type import SupportedEndpointType, SupportedEndpointTypeDict


class DescribeEndpointTypesResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    supported_endpoint_types: Optional[list[SupportedEndpointType]] = Field(
        default=UNSET, alias="SupportedEndpointTypes"
    )
    """The types of endpoints that are supported."""


class DescribeEndpointTypesResponseDict(TypedDict):
    marker: NotRequired[str]
    supported_endpoint_types: NotRequired[list[SupportedEndpointTypeDict]]
