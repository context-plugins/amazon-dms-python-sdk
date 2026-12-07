from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_version import EngineVersion, EngineVersionDict


class DescribeEngineVersionsResponse(SdkBaseModel):
    engine_versions: Optional[list[EngineVersion]] = Field(default=UNSET, alias="EngineVersions")
    """Returned EngineVersion objects that describe the replication instance engine versions used in the project."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeEngineVersionsResponseDict(TypedDict):
    engine_versions: NotRequired[list[EngineVersionDict]]
    marker: NotRequired[str]
