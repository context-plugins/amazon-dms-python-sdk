from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .kerberos_authentication_settings import KerberosAuthenticationSettings, KerberosAuthenticationSettingsDict
from .replication_pending_modified_values import ReplicationPendingModifiedValues, ReplicationPendingModifiedValuesDict
from .replication_subnet_group import ReplicationSubnetGroup, ReplicationSubnetGroupDict
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class ReplicationInstance(SdkBaseModel):
    replication_instance_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceIdentifier")
    """The replication instance identifier is a required parameter. This parameter is stored as a lowercase string.
    Constraints: Must contain 1-63 alphanumeric characters or hyphens. First character must be a letter. Cannot end with
    a hyphen or contain two consecutive hyphens. Example: myrepinstance"""

    replication_instance_class: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceClass")
    """The compute and memory capacity of the replication instance as defined for the specified replication instance
    class. It is a required parameter, although a default value is pre-selected in the DMS console. For more information
    on the settings and capacities for the available replication instance classes, see Selecting the right DMS
    replication instance for your migration."""

    replication_instance_status: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceStatus")
    """The status of the replication instance. The possible return values include: "available" "creating" "deleted"
    "deleting" "failed" "modifying" "upgrading" "rebooting" "resetting-master-credentials" "storage-full"
    "incompatible-credentials" "incompatible-network" "maintenance"
    """

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """The amount of storage (in gigabytes) that is allocated for the replication instance."""

    instance_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InstanceCreateTime")
    """The time the replication instance was created."""

    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """The VPC security group for the instance."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the instance."""

    replication_subnet_group: Optional[ReplicationSubnetGroup] = Field(default=UNSET, alias="ReplicationSubnetGroup")
    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The maintenance window times for the replication instance. Any pending upgrades to the replication instance are
    performed during this time."""

    pending_modified_values: Optional[ReplicationPendingModifiedValues] = Field(
        default=UNSET, alias="PendingModifiedValues"
    )
    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the replication instance is a Multi-AZ deployment. You can't set the AvailabilityZone parameter
    if the Multi-AZ parameter is set to true."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version number of the replication instance. If an engine version number is not specified when a
    replication instance is created, the default is the latest engine version available. When modifying a major engine
    version of an instance, also set AllowMajorVersionUpgrade to true."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """Boolean value indicating if minor version upgrades will be automatically applied to the instance."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the data on the replication instance. If you don't specify a value
    for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key for
    your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each
    Amazon Web Services Region."""

    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    replication_instance_public_ip_address: Optional[str] = Field(
        default=UNSET, alias="ReplicationInstancePublicIpAddress"
    )
    """The public IP address of the replication instance."""

    replication_instance_private_ip_address: Optional[str] = Field(
        default=UNSET, alias="ReplicationInstancePrivateIpAddress"
    )
    """The private IP address of the replication instance."""

    replication_instance_public_ip_addresses: Optional[list[str]] = Field(
        default=UNSET, alias="ReplicationInstancePublicIpAddresses"
    )
    """One or more public IP addresses for the replication instance."""

    replication_instance_private_ip_addresses: Optional[list[str]] = Field(
        default=UNSET, alias="ReplicationInstancePrivateIpAddresses"
    )
    """One or more private IP addresses for the replication instance."""

    replication_instance_ipv6_addresses: Optional[list[str]] = Field(
        default=UNSET, alias="ReplicationInstanceIpv6Addresses"
    )
    """One or more IPv6 addresses for the replication instance."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Specifies the accessibility options for the replication instance. A value of true represents an instance with a
    public IP address. A value of false represents an instance with a private IP address. The default value is true."""

    secondary_availability_zone: Optional[str] = Field(default=UNSET, alias="SecondaryAvailabilityZone")
    """The Availability Zone of the standby replication instance in a Multi-AZ deployment."""

    free_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FreeUntil")
    """The expiration date of the free replication instance that is part of the Free DMS program."""

    dns_name_servers: Optional[str] = Field(default=UNSET, alias="DnsNameServers")
    """The DNS name servers supported for the replication instance to access your on-premise source or target
    database."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports
    both IPv4 and IPv6 addressing. IPv6 only is not yet supported."""

    kerberos_authentication_settings: Optional[KerberosAuthenticationSettings] = Field(
        default=UNSET, alias="KerberosAuthenticationSettings"
    )


class ReplicationInstanceDict(TypedDict):
    replication_instance_identifier: NotRequired[str]
    replication_instance_class: NotRequired[str]
    replication_instance_status: NotRequired[str]
    allocated_storage: NotRequired[int]
    instance_create_time: NotRequired[RFC3339DateTime]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    availability_zone: NotRequired[str]
    replication_subnet_group: NotRequired[ReplicationSubnetGroupDict]
    preferred_maintenance_window: NotRequired[str]
    pending_modified_values: NotRequired[ReplicationPendingModifiedValuesDict]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    kms_key_id: NotRequired[str]
    replication_instance_arn: NotRequired[str]
    replication_instance_public_ip_address: NotRequired[str]
    replication_instance_private_ip_address: NotRequired[str]
    replication_instance_public_ip_addresses: NotRequired[list[str]]
    replication_instance_private_ip_addresses: NotRequired[list[str]]
    replication_instance_ipv6_addresses: NotRequired[list[str]]
    publicly_accessible: NotRequired[bool]
    secondary_availability_zone: NotRequired[str]
    free_until: NotRequired[RFC3339DateTime]
    dns_name_servers: NotRequired[str]
    network_type: NotRequired[str]
    kerberos_authentication_settings: NotRequired[KerberosAuthenticationSettingsDict]
