from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kerberos_authentication_settings import KerberosAuthenticationSettings, KerberosAuthenticationSettingsDict
from .tag_model import TagModel, TagModelDict


class CreateReplicationInstanceMessage(SdkBaseModel):
    replication_instance_identifier: str = Field(alias="ReplicationInstanceIdentifier")
    """The replication instance identifier. This parameter is stored as a lowercase string. Constraints: Must contain
    1-63 alphanumeric characters or hyphens. First character must be a letter. Can't end with a hyphen or contain two
    consecutive hyphens. Example: myrepinstance"""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """The amount of storage (in gigabytes) to be initially allocated for the replication instance."""

    replication_instance_class: str = Field(alias="ReplicationInstanceClass")
    """The compute and memory capacity of the replication instance as defined for the specified replication instance
    class. For example to specify the instance class dms.c4.large, set this parameter to "dms.c4.large". For more
    information on the settings and capacities for the available replication instance classes, see Choosing the right
    DMS replication instance; and, Selecting the best size for a replication instance."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """Specifies the VPC security group to be used with the replication instance. The VPC security group must work with
    the VPC containing the replication instance."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the replication instance will be created. The default value is a random,
    system-chosen Availability Zone in the endpoint's Amazon Web Services Region, for example: us-east-1d."""

    replication_subnet_group_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationSubnetGroupIdentifier")
    """A subnet group to associate with the replication instance."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi Default: A 30-minute window selected at random from an 8-hour block of time per Amazon Web
    Services Region, occurring on a random day of the week. Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun Constraints:
    Minimum 30-minute window."""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the replication instance is a Multi-AZ deployment. You can't set the AvailabilityZone parameter
    if the Multi-AZ parameter is set to true."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version number of the replication instance. If an engine version number is not specified when a
    replication instance is created, the default is the latest engine version available."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """A value that indicates whether minor engine upgrades are applied automatically to the replication instance during
    the maintenance window. This parameter defaults to true. Default: true"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the replication instance."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the data on the replication instance. If you don't specify a value
    for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key for
    your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each
    Amazon Web Services Region."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Specifies the accessibility options for the replication instance. A value of true represents an instance with a
    public IP address. A value of false represents an instance with a private IP address. The default value is true."""

    dns_name_servers: Optional[str] = Field(default=UNSET, alias="DnsNameServers")
    """A list of custom DNS name servers supported for the replication instance to access your on-premise source or
    target database. This list overrides the default name servers supported by the replication instance. You can specify
    a comma-separated list of internet addresses for up to four on-premise DNS name servers. For example:
    "1.1.1.1,2.2.2.2,3.3.3.3,4.4.4.4"
    """

    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """A friendly name for the resource identifier at the end of the EndpointArn response parameter that is returned in
    the created Endpoint object. The value for this parameter can have up to 31 characters. It can contain only ASCII
    letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only
    begin with a letter, such as Example-App-ARN1. For example, this value might result in the EndpointArn value
    arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1. If you don't specify a ResourceIdentifier value, DMS
    generates a default identifier value"""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports
    both IPv4 and IPv6 addressing. IPv6 only is not yet supported."""

    kerberos_authentication_settings: Optional[KerberosAuthenticationSettings] = Field(
        default=UNSET, alias="KerberosAuthenticationSettings"
    )


class CreateReplicationInstanceMessageDict(TypedDict):
    replication_instance_identifier: str
    allocated_storage: NotRequired[int]
    replication_instance_class: str
    vpc_security_group_ids: NotRequired[list[str]]
    availability_zone: NotRequired[str]
    replication_subnet_group_identifier: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    kms_key_id: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    dns_name_servers: NotRequired[str]
    resource_identifier: NotRequired[str]
    network_type: NotRequired[str]
    kerberos_authentication_settings: NotRequired[KerberosAuthenticationSettingsDict]
