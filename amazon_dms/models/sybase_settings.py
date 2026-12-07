from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SybaseSettings(SdkBaseModel):
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port. The default is 5000."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """Fully qualified domain name of the endpoint."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the SAP
    ASE endpoint. You can specify one of two sets of values for these permissions. You can specify the values for this
    setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName, and
    Port. You can't specify both. For more"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the SAP SAE endpoint
    connection details."""


class SybaseSettingsDict(TypedDict):
    database_name: NotRequired[str]
    password: NotRequired[str]
    port: NotRequired[int]
    server_name: NotRequired[str]
    username: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
