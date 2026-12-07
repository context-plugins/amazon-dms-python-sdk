from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationInstanceMessage(SdkBaseModel):
    replication_instance_arn: str = Field(alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance to be deleted."""


class DeleteReplicationInstanceMessageDict(TypedDict):
    replication_instance_arn: str
