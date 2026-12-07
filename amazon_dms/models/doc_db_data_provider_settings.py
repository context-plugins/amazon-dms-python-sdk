from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_doc_db_data_provider_settings import SslModeDocDbDataProviderSettingsOrStr


class DocDbDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the source DocumentDB server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the DocumentDB data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the DocumentDB data provider."""

    ssl_mode: Optional[SslModeDocDbDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the DocumentDB data provider. The default value is none."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""


class DocDbDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeDocDbDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
