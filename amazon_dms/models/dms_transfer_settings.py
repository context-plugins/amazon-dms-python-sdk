from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DmsTransferSettings(SdkBaseModel):
    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) used by the service access IAM role. The role must allow the iam:PassRole
    action."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The name of the S3 bucket to use."""


class DmsTransferSettingsDict(TypedDict):
    service_access_role_arn: NotRequired[str]
    bucket_name: NotRequired[str]
