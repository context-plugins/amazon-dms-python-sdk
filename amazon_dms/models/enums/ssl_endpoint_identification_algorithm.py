from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslEndpointIdentificationAlgorithm(str, Enum):
    """Sets hostname verification for the certificate. This setting is supported in DMS version 3.5.1 and later."""

    NONE = "none"
    HTTPS = "https"

    __str__ = str.__str__


SslEndpointIdentificationAlgorithmOrStr: TypeAlias = Annotated[
    SslEndpointIdentificationAlgorithm | str, open_enum_validator(SslEndpointIdentificationAlgorithm)
]
