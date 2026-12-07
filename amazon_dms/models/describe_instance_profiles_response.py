from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class DescribeInstanceProfilesResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that makes it possible to display the next page of results. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. If Marker is returned by a previous response, there are more results available. The value of Marker is a
    unique pagination token for each page. To retrieve the next page, make the call again using the returned token and
    keeping all other arguments unchanged."""

    instance_profiles: Optional[list[InstanceProfile]] = Field(default=UNSET, alias="InstanceProfiles")
    """A description of instance profiles."""


class DescribeInstanceProfilesResponseDict(TypedDict):
    marker: NotRequired[str]
    instance_profiles: NotRequired[list[InstanceProfileDict]]
