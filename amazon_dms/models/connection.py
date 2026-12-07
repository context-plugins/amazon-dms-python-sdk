from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Connection(SdkBaseModel):
    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The ARN of the replication instance."""

    endpoint_arn: Optional[str] = Field(default=UNSET, alias="EndpointArn")
    """The ARN string that uniquely identifies the endpoint."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The connection status. This parameter can return one of the following values: "successful" "testing" "failed"
    "deleting"
    """

    last_failure_message: Optional[str] = Field(default=UNSET, alias="LastFailureMessage")
    """The error message when the connection last failed."""

    endpoint_identifier: Optional[str] = Field(default=UNSET, alias="EndpointIdentifier")
    """The identifier of the endpoint. Identifiers must begin with a letter and must contain only ASCII letters, digits,
    and hyphens. They can't end with a hyphen or contain two consecutive hyphens."""

    replication_instance_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceIdentifier")
    """The replication instance identifier. This parameter is stored as a lowercase string."""


class ConnectionDict(TypedDict):
    replication_instance_arn: NotRequired[str]
    endpoint_arn: NotRequired[str]
    status: NotRequired[str]
    last_failure_message: NotRequired[str]
    endpoint_identifier: NotRequired[str]
    replication_instance_identifier: NotRequired[str]
