from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestConnectionMessage(SdkBaseModel):
    replication_instance_arn: str = Field(alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    endpoint_arn: str = Field(alias="EndpointArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the endpoint."""


class TestConnectionMessageDict(TypedDict):
    replication_instance_arn: str
    endpoint_arn: str
