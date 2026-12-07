from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopReplicationMessage(SdkBaseModel):
    replication_config_arn: str = Field(alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication to stop."""


class StopReplicationMessageDict(TypedDict):
    replication_config_arn: str
