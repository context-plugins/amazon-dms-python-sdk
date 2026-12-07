from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_maria_db_data_provider_settings import SslModeMariaDbDataProviderSettingsOrStr


class MariaDbDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the MariaDB server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the MariaDB data provider"""

    ssl_mode: Optional[SslModeMariaDbDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the MariaDB data provider. The default value is none."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    s3_path: Optional[str] = Field(default=UNSET, alias="S3Path")
    """The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema."""

    s3_access_role_arn: Optional[str] = Field(default=UNSET, alias="S3AccessRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class MariaDbDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    ssl_mode: NotRequired[SslModeMariaDbDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
    s3_path: NotRequired[str]
    s3_access_role_arn: NotRequired[str]
