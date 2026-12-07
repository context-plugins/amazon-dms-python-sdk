from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationConfigMessage(SdkBaseModel):
    replication_config_arn: str = Field(alias="ReplicationConfigArn")
    """The replication config to delete."""


class DeleteReplicationConfigMessageDict(TypedDict):
    replication_config_arn: str
