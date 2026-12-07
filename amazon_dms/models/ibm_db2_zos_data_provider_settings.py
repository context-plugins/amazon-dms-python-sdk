from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_ibm_db2_zos_data_provider_settings import SslModeIbmDb2ZOsDataProviderSettingsOrStr


class IbmDb2ZOsDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the DB2 for z/OS server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the DB2 for z/OS data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the DB2 for z/OS data provider."""

    ssl_mode: Optional[SslModeIbmDb2ZOsDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the DB2 for z/OS data provider. The default value is none. Valid Values: none and
    verify-ca."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    s3_path: Optional[str] = Field(default=UNSET, alias="S3Path")
    """The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema."""

    s3_access_role_arn: Optional[str] = Field(default=UNSET, alias="S3AccessRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class IbmDb2ZOsDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeIbmDb2ZOsDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
    s3_path: NotRequired[str]
    s3_access_role_arn: NotRequired[str]
