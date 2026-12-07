from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationPendingModifiedValues(SdkBaseModel):
    replication_instance_class: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceClass")
    """The compute and memory capacity of the replication instance as defined for the specified replication instance
    class. For more information on the settings and capacities for the available replication instance classes, see
    Selecting the right DMS replication instance for your migration."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """The amount of storage (in gigabytes) that is allocated for the replication instance."""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the replication instance is a Multi-AZ deployment. You can't set the AvailabilityZone parameter
    if the Multi-AZ parameter is set to true."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version number of the replication instance."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports
    both IPv4 and IPv6 addressing. IPv6 only is not yet supported."""


class ReplicationPendingModifiedValuesDict(TypedDict):
    replication_instance_class: NotRequired[str]
    allocated_storage: NotRequired[int]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    network_type: NotRequired[str]
