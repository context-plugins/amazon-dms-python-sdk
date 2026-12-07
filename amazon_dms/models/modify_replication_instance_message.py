from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kerberos_authentication_settings import KerberosAuthenticationSettings, KerberosAuthenticationSettingsDict


class ModifyReplicationInstanceMessage(SdkBaseModel):
    replication_instance_arn: str = Field(alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """The amount of storage (in gigabytes) to be allocated for the replication instance."""

    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    """Indicates whether the changes should be applied immediately or during the next maintenance window."""

    replication_instance_class: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceClass")
    """The compute and memory capacity of the replication instance as defined for the specified replication instance
    class. For example to specify the instance class dms.c4.large, set this parameter to "dms.c4.large". For more
    information on the settings and capacities for the available replication instance classes, see Selecting the right
    DMS replication instance for your migration."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """Specifies the VPC security group to be used with the replication instance. The VPC security group must work with
    the VPC containing the replication instance."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range (in UTC) during which system maintenance can occur, which might result in an outage.
    Changing this parameter does not result in an outage, except in the following situation, and the change is
    asynchronously applied as soon as possible. If moving this window to the current time, there must be at least 30
    minutes between the current time and end of the window to ensure pending changes are applied. Default: Uses existing
    setting Format: ddd:hh24:mi-ddd:hh24:mi Valid Days: Mon | Tue | Wed | Thu | Fri | Sat | Sun Constraints: Must be at
    least 30 minutes"""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the replication instance is a Multi-AZ deployment. You can't set the AvailabilityZone parameter
    if the Multi-AZ parameter is set to true."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version number of the replication instance. When modifying a major engine version of an instance, also
    set AllowMajorVersionUpgrade to true."""

    allow_major_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AllowMajorVersionUpgrade")
    """Indicates that major version upgrades are allowed. Changing this parameter does not result in an outage, and the
    change is asynchronously applied as soon as possible. This parameter must be set to true when specifying a value for
    the EngineVersion parameter that is a different major version than the replication instance's current version."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """A value that indicates that minor version upgrades are applied automatically to the replication instance during
    the maintenance window. Changing this parameter doesn't result in an outage, except in the case described following.
    The change is asynchronously applied as soon as possible. An outage does result if these factors apply: This
    parameter is set to true during the maintenance window. A newer minor version is available. DMS has enabled
    automatic patching for the given engine version."""

    replication_instance_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceIdentifier")
    """The replication instance identifier. This parameter is stored as a lowercase string."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports
    both IPv4 and IPv6 addressing. IPv6 only is not yet supported."""

    kerberos_authentication_settings: Optional[KerberosAuthenticationSettings] = Field(
        default=UNSET, alias="KerberosAuthenticationSettings"
    )


class ModifyReplicationInstanceMessageDict(TypedDict):
    replication_instance_arn: str
    allocated_storage: NotRequired[int]
    apply_immediately: NotRequired[bool]
    replication_instance_class: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    preferred_maintenance_window: NotRequired[str]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    allow_major_version_upgrade: NotRequired[bool]
    auto_minor_version_upgrade: NotRequired[bool]
    replication_instance_identifier: NotRequired[str]
    network_type: NotRequired[str]
    kerberos_authentication_settings: NotRequired[KerberosAuthenticationSettingsDict]
