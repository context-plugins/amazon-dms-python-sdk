from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RebootReplicationInstanceMessage(SdkBaseModel):
    replication_instance_arn: str = Field(alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    force_failover: Optional[bool] = Field(default=UNSET, alias="ForceFailover")
    """If this parameter is true, the reboot is conducted through a Multi-AZ failover. If the instance isn't configured
    for Multi-AZ, then you can't specify true. ( --force-planned-failover and --force-failover can't both be set to
    true.)"""

    force_planned_failover: Optional[bool] = Field(default=UNSET, alias="ForcePlannedFailover")
    """If this parameter is true, the reboot is conducted through a planned Multi-AZ failover where resources are
    released and cleaned up prior to conducting the failover. If the instance isn''t configured for Multi-AZ, then you
    can't specify true. ( --force-planned-failover and --force-failover can't both be set to true.)"""


class RebootReplicationInstanceMessageDict(TypedDict):
    replication_instance_arn: str
    force_failover: NotRequired[bool]
    force_planned_failover: NotRequired[bool]
