from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataProviderDescriptorDefinition(SdkBaseModel):
    data_provider_identifier: str = Field(alias="DataProviderIdentifier")
    """The name or Amazon Resource Name (ARN) of the data provider."""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The identifier of the Amazon Web Services Secrets Manager Secret used to store access credentials for the data
    provider."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The ARN of the role used to access Amazon Web Services Secrets Manager."""


class DataProviderDescriptorDefinitionDict(TypedDict):
    data_provider_identifier: str
    secrets_manager_secret_id: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
