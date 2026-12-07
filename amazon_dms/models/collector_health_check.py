from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.collector_status import CollectorStatusOrStr


class CollectorHealthCheck(SdkBaseModel):
    collector_status: Optional[CollectorStatusOrStr] = Field(default=UNSET, alias="CollectorStatus")
    """The status of the Fleet Advisor collector."""

    local_collector_s3_access: Optional[bool] = Field(default=UNSET, alias="LocalCollectorS3Access")
    """Whether the local collector can access its Amazon S3 bucket."""

    web_collector_s3_access: Optional[bool] = Field(default=UNSET, alias="WebCollectorS3Access")
    """Whether the web collector can access its Amazon S3 bucket."""

    web_collector_granted_role_based_access: Optional[bool] = Field(
        default=UNSET, alias="WebCollectorGrantedRoleBasedAccess"
    )
    """Whether the role that you provided when creating the Fleet Advisor collector has sufficient permissions to access
    the Fleet Advisor web collector."""


class CollectorHealthCheckDict(TypedDict):
    collector_status: NotRequired[CollectorStatusOrStr]
    local_collector_s3_access: NotRequired[bool]
    web_collector_s3_access: NotRequired[bool]
    web_collector_granted_role_based_access: NotRequired[bool]
