from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityProtocol(str, Enum):
    """Set secure connection to a Kafka target endpoint using Transport Layer Security (TLS). Options include
    ssl-encryption, ssl-authentication, and sasl-ssl. sasl-ssl requires SaslUsername and SaslPassword."""

    PLAINTEXT = "plaintext"
    SSL_AUTHENTICATION = "ssl-authentication"
    SSL_ENCRYPTION = "ssl-encryption"
    SASL_SSL = "sasl-ssl"

    __str__ = str.__str__


SecurityProtocolOrStr: TypeAlias = Annotated[SecurityProtocol | str, open_enum_validator(SecurityProtocol)]
