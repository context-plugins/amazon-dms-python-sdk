from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_ibm_db2_luw_data_provider_settings import SslModeIbmDb2LuwDataProviderSettingsOrStr


class IbmDb2LuwDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the DB2 LUW server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the DB2 LUW data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the DB2 LUW data provider."""

    ssl_mode: Optional[SslModeIbmDb2LuwDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the DB2 LUW data provider. The default value is none. Valid Values: none and
    verify-ca."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    encryption_algorithm: Optional[int] = Field(default=UNSET, alias="EncryptionAlgorithm")
    """The encryption algorithm used for securing the connection to the IBM DB2 LUW database server. You can provide an
    integer value corresponding to a specific encryption algorithm, or leave this parameter empty to use the default
    behavior."""

    security_mechanism: Optional[int] = Field(default=UNSET, alias="SecurityMechanism")
    """The security mechanism used for authenticating the connection to the IBM DB2 LUW database server. You can provide
    an integer value corresponding to a specific security mechanism, or leave this parameter empty to use the default
    behavior."""

    s3_path: Optional[str] = Field(default=UNSET, alias="S3Path")
    """The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema."""

    s3_access_role_arn: Optional[str] = Field(default=UNSET, alias="S3AccessRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class IbmDb2LuwDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeIbmDb2LuwDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
    encryption_algorithm: NotRequired[int]
    security_mechanism: NotRequired[int]
    s3_path: NotRequired[str]
    s3_access_role_arn: NotRequired[str]
