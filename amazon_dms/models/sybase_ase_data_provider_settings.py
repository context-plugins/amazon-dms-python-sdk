from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_sybase_ase_data_provider_settings import SslModeSybaseAseDataProviderSettingsOrStr


class SybaseAseDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the SAP ASE server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the SAP ASE data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the SAP ASE data provider."""

    ssl_mode: Optional[SslModeSybaseAseDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the SAP ASE data provider. The default value is none."""

    encrypt_password: Optional[bool] = Field(default=UNSET, alias="EncryptPassword")
    """Specifies whether to encrypt the password when connecting to the Sybase ASE database. When set to true, the
    connection password is encrypted during transmission. Default is true."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""


class SybaseAseDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeSybaseAseDataProviderSettingsOrStr]
    encrypt_password: NotRequired[bool]
    certificate_arn: NotRequired[str]
