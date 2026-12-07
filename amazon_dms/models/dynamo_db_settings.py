from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DynamoDbSettings(SdkBaseModel):
    service_access_role_arn: str = Field(alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the iam:PassRole
    action."""


class DynamoDbSettingsDict(TypedDict):
    service_access_role_arn: str
