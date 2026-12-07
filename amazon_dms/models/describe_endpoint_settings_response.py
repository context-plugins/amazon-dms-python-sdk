from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_setting import EndpointSetting, EndpointSettingDict


class DescribeEndpointSettingsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    endpoint_settings: Optional[list[EndpointSetting]] = Field(default=UNSET, alias="EndpointSettings")
    """Descriptions of the endpoint settings available for your source or target database engine."""


class DescribeEndpointSettingsResponseDict(TypedDict):
    marker: NotRequired[str]
    endpoint_settings: NotRequired[list[EndpointSettingDict]]
