from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcSecurityGroupMembership(SdkBaseModel):
    vpc_security_group_id: Optional[str] = Field(default=UNSET, alias="VpcSecurityGroupId")
    """The VPC security group ID."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the VPC security group."""


class VpcSecurityGroupMembershipDict(TypedDict):
    vpc_security_group_id: NotRequired[str]
    status: NotRequired[str]
