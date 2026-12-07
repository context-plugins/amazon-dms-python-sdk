from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_type_redis_settings import AuthTypeRedisSettingsOrStr
from .enums.ssl_security_protocol import SslSecurityProtocolOrStr


class RedisSettings(SdkBaseModel):
    server_name: str = Field(alias="ServerName")
    """Fully qualified domain name of the endpoint."""

    port: int = Field(alias="Port")
    """Transmission Control Protocol (TCP) port for the endpoint."""

    ssl_security_protocol: Optional[SslSecurityProtocolOrStr] = Field(default=UNSET, alias="SslSecurityProtocol")
    """The connection to a Redis target endpoint using Transport Layer Security (TLS). Valid values include plaintext
    and ssl-encryption. The default is ssl-encryption. The ssl-encryption option makes an encrypted connection.
    Optionally, you can identify an Amazon Resource Name (ARN) for an SSL certificate authority (CA) using the
    SslCaCertificateArn setting. If an ARN isn't given for a CA, DMS uses the Amazon root CA. The plaintext option
    doesn't provide Transport Layer Security (TLS) encryption for traffic between endpoint and database."""

    auth_type: Optional[AuthTypeRedisSettingsOrStr] = Field(default=UNSET, alias="AuthType")
    """The type of authentication to perform when connecting to a Redis target. Options include none, auth-token, and
    auth-role. The auth-token option requires an AuthPassword value to be provided. The auth-role option requires
    AuthUserName and AuthPassword values to be provided."""

    auth_user_name: Optional[str] = Field(default=UNSET, alias="AuthUserName")
    """The user name provided with the auth-role option of the AuthType setting for a Redis target endpoint."""

    auth_password: Optional[str] = Field(default=UNSET, alias="AuthPassword")
    """The password provided with the auth-role and auth-token options of the AuthType setting for a Redis target
    endpoint."""

    ssl_ca_certificate_arn: Optional[str] = Field(default=UNSET, alias="SslCaCertificateArn")
    """The Amazon Resource Name (ARN) for the certificate authority (CA) that DMS uses to connect to your Redis target
    endpoint."""


class RedisSettingsDict(TypedDict):
    server_name: str
    port: int
    ssl_security_protocol: NotRequired[SslSecurityProtocolOrStr]
    auth_type: NotRequired[AuthTypeRedisSettingsOrStr]
    auth_user_name: NotRequired[str]
    auth_password: NotRequired[str]
    ssl_ca_certificate_arn: NotRequired[str]
