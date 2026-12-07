from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReloadReplicationTablesResponse(SdkBaseModel):
    replication_config_arn: Optional[str] = Field(default=UNSET, alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication config for which to reload tables."""


class ReloadReplicationTablesResponseDict(TypedDict):
    replication_config_arn: NotRequired[str]
