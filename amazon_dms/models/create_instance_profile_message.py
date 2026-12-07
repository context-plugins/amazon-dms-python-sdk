from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateInstanceProfileMessage(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the instance profile will be created. The default value is a random, system-chosen
    Availability Zone in the Amazon Web Services Region where your data provider is created, for examplem us-east-1d."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance
    profile. If you don't specify a value for the KmsKeyArn parameter, then DMS uses an Amazon Web Services owned
    encryption key to encrypt your resources."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Specifies the accessibility options for the instance profile. A value of true represents an instance profile with
    a public IP address. A value of false represents an instance profile with a private IP address. The default value is
    true."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the instance profile."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """Specifies the network type for the instance profile. A value of IPV4 represents an instance profile with IPv4
    network type and only supports IPv4 addressing. A value of IPV6 represents an instance profile with IPv6 network
    type and only supports IPv6 addressing. A value of DUAL represents an instance profile with dual network type that
    supports IPv4 and IPv6 addressing."""

    instance_profile_name: Optional[str] = Field(default=UNSET, alias="InstanceProfileName")
    """A user-friendly name for the instance profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the instance profile."""

    subnet_group_identifier: Optional[str] = Field(default=UNSET, alias="SubnetGroupIdentifier")
    """A subnet group to associate with the instance profile."""

    vpc_security_groups: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """Specifies the VPC security group names to be used with the instance profile. The VPC security group must work
    with the VPC containing the instance profile."""


class CreateInstanceProfileMessageDict(TypedDict):
    availability_zone: NotRequired[str]
    kms_key_arn: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    network_type: NotRequired[str]
    instance_profile_name: NotRequired[str]
    description: NotRequired[str]
    subnet_group_identifier: NotRequired[str]
    vpc_security_groups: NotRequired[list[str]]
