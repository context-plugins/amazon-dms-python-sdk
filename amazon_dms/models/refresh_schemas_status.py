from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class RefreshSchemasStatus(SdkBaseModel):
    endpoint_arn: Optional[str] = Field(default=UNSET, alias="EndpointArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the endpoint."""

    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of the schema."""

    last_refresh_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastRefreshDate")
    """The date the schema was last refreshed."""

    last_failure_message: Optional[str] = Field(default=UNSET, alias="LastFailureMessage")
    """The last failure message for the schema."""


class RefreshSchemasStatusDict(TypedDict):
    endpoint_arn: NotRequired[str]
    replication_instance_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    last_refresh_date: NotRequired[RFC3339DateTime]
    last_failure_message: NotRequired[str]
