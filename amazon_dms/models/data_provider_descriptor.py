from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataProviderDescriptor(SdkBaseModel):
    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The identifier of the Amazon Web Services Secrets Manager Secret used to store access credentials for the data
    provider."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The ARN of the role used to access Amazon Web Services Secrets Manager."""

    data_provider_name: Optional[str] = Field(default=UNSET, alias="DataProviderName")
    """The user-friendly name of the data provider."""

    data_provider_arn: Optional[str] = Field(default=UNSET, alias="DataProviderArn")
    """The Amazon Resource Name (ARN) of the data provider."""


class DataProviderDescriptorDict(TypedDict):
    secrets_manager_secret_id: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    data_provider_name: NotRequired[str]
    data_provider_arn: NotRequired[str]
