from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.release_status import ReleaseStatusOrStr


class OrderableReplicationInstance(SdkBaseModel):
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the replication engine."""

    replication_instance_class: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceClass")
    """The compute and memory capacity of the replication instance as defined for the specified replication instance
    class. For example to specify the instance class dms.c4.large, set this parameter to "dms.c4.large". For more
    information on the settings and capacities for the available replication instance classes, see Selecting the right
    DMS replication instance for your migration."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The type of storage used by the replication instance."""

    min_allocated_storage: Optional[int] = Field(default=UNSET, alias="MinAllocatedStorage")
    """The minimum amount of storage (in gigabytes) that can be allocated for the replication instance."""

    max_allocated_storage: Optional[int] = Field(default=UNSET, alias="MaxAllocatedStorage")
    """The minimum amount of storage (in gigabytes) that can be allocated for the replication instance."""

    default_allocated_storage: Optional[int] = Field(default=UNSET, alias="DefaultAllocatedStorage")
    """The default amount of storage (in gigabytes) that is allocated for the replication instance."""

    included_allocated_storage: Optional[int] = Field(default=UNSET, alias="IncludedAllocatedStorage")
    """The amount of storage (in gigabytes) that is allocated for the replication instance."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """List of Availability Zones for this replication instance."""

    release_status: Optional[ReleaseStatusOrStr] = Field(default=UNSET, alias="ReleaseStatus")
    """The value returned when the specified EngineVersion of the replication instance is in Beta or test mode. This
    indicates some features might not work as expected. DMS supports the ReleaseStatus parameter in versions 3.1.4 and
    later."""


class OrderableReplicationInstanceDict(TypedDict):
    engine_version: NotRequired[str]
    replication_instance_class: NotRequired[str]
    storage_type: NotRequired[str]
    min_allocated_storage: NotRequired[int]
    max_allocated_storage: NotRequired[int]
    default_allocated_storage: NotRequired[int]
    included_allocated_storage: NotRequired[int]
    availability_zones: NotRequired[list[str]]
    release_status: NotRequired[ReleaseStatusOrStr]
