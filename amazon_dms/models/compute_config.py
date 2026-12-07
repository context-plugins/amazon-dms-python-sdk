from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputeConfig(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the DMS Serverless replication using this configuration will run. The default value
    is a random, system-chosen Availability Zone in the configuration's Amazon Web Services Region, for example,
    "us-west-2". You can't set this parameter if the MultiAZ parameter is set to true."""

    dns_name_servers: Optional[str] = Field(default=UNSET, alias="DnsNameServers")
    """A list of custom DNS name servers supported for the DMS Serverless replication to access your source or target
    database. This list overrides the default name servers supported by the DMS Serverless replication. You can specify
    a comma-separated list of internet addresses for up to four DNS name servers. For example:
    "1.1.1.1,2.2.2.2,3.3.3.3,4.4.4.4"
    """

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An Key Management Service (KMS) key Amazon Resource Name (ARN) that is used to encrypt the data during DMS
    Serverless replication. If you don't specify a value for the KmsKeyId parameter, DMS uses your default encryption
    key. KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account
    has a different default encryption key for each Amazon Web Services Region."""

    max_capacity_units: Optional[int] = Field(default=UNSET, alias="MaxCapacityUnits")
    """Specifies the maximum value of the DMS capacity units (DCUs) for which a given DMS Serverless replication can be
    provisioned. A single DCU is 2GB of RAM, with 1 DCU as the minimum value allowed. The list of valid DCU values
    includes 1, 2, 4, 8, 16, 32, 64, 128, 192, 256, and 384. So, the maximum value that you can specify for DMS
    Serverless is 384. The MaxCapacityUnits parameter is the only DCU parameter you are required to specify."""

    min_capacity_units: Optional[int] = Field(default=UNSET, alias="MinCapacityUnits")
    """Specifies the minimum value of the DMS capacity units (DCUs) for which a given DMS Serverless replication can be
    provisioned. A single DCU is 2GB of RAM, with 1 DCU as the minimum value allowed. The list of valid DCU values
    includes 1, 2, 4, 8, 16, 32, 64, 128, 192, 256, and 384. So, the minimum DCU value that you can specify for DMS
    Serverless is 1. If you don't set this value, DMS sets this parameter to the minimum DCU value allowed, 1. If there
    is no current source activity, DMS scales down your replication until it reaches the value specified in
    MinCapacityUnits."""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the DMS Serverless replication is a Multi-AZ deployment. You can't set the AvailabilityZone
    parameter if the MultiAZ parameter is set to true."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur for the DMS Serverless replication, in Universal
    Coordinated Time (UTC). The format is ddd:hh24:mi-ddd:hh24:mi. The default is a 30-minute window selected at random
    from an 8-hour block of time per Amazon Web Services Region. This maintenance occurs on a random day of the week.
    Valid values for days of the week include Mon, Tue, Wed, Thu, Fri, Sat, and Sun. Constraints include a minimum
    30-minute window."""

    replication_subnet_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationSubnetGroupId")
    """Specifies a subnet group identifier to associate with the DMS Serverless replication."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """Specifies the virtual private cloud (VPC) security group to use with the DMS Serverless replication. The VPC
    security group must work with the VPC containing the replication."""


class ComputeConfigDict(TypedDict):
    availability_zone: NotRequired[str]
    dns_name_servers: NotRequired[str]
    kms_key_id: NotRequired[str]
    max_capacity_units: NotRequired[int]
    min_capacity_units: NotRequired[int]
    multi_az: NotRequired[bool]
    preferred_maintenance_window: NotRequired[str]
    replication_subnet_group_id: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
