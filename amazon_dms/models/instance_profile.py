from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InstanceProfile(SdkBaseModel):
    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="InstanceProfileArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the instance profile."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the instance profile runs."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance
    profile. If you don't specify a value for the KmsKeyArn parameter, then DMS uses an Amazon Web Services owned
    encryption key to encrypt your resources."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Specifies the accessibility options for the instance profile. A value of true represents an instance profile with
    a public IP address. A value of false represents an instance profile with a private IP address. The default value is
    true."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """Specifies the network type for the instance profile. A value of IPV4 represents an instance profile with IPv4
    network type and only supports IPv4 addressing. A value of IPV6 represents an instance profile with IPv6 network
    type and only supports IPv6 addressing. A value of DUAL represents an instance profile with dual network type that
    supports IPv4 and IPv6 addressing."""

    instance_profile_name: Optional[str] = Field(default=UNSET, alias="InstanceProfileName")
    """The user-friendly name for the instance profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the instance profile. Descriptions can have up to 31 characters. A description can contain only
    ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and
    can only begin with a letter."""

    instance_profile_creation_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="InstanceProfileCreationTime"
    )
    """The time the instance profile was created."""

    subnet_group_identifier: Optional[str] = Field(default=UNSET, alias="SubnetGroupIdentifier")
    """The identifier of the subnet group that is associated with the instance profile."""

    vpc_security_groups: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """The VPC security groups that are used with the instance profile. The VPC security group must work with the VPC
    containing the instance profile."""


class InstanceProfileDict(TypedDict):
    instance_profile_arn: NotRequired[str]
    availability_zone: NotRequired[str]
    kms_key_arn: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    network_type: NotRequired[str]
    instance_profile_name: NotRequired[str]
    description: NotRequired[str]
    instance_profile_creation_time: NotRequired[RFC3339DateTime]
    subnet_group_identifier: NotRequired[str]
    vpc_security_groups: NotRequired[list[str]]
