from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SaslMechanism(str, Enum):
    """For SASL/SSL authentication, DMS supports the SCRAM-SHA-512 mechanism by default. DMS versions 3.5.0 and later
    also support the PLAIN mechanism. To use the PLAIN mechanism, set this parameter to PLAIN."""

    SCRAM_SHA_512 = "scram-sha-512"
    PLAIN = "plain"

    __str__ = str.__str__


SaslMechanismOrStr: TypeAlias = Annotated[SaslMechanism | str, open_enum_validator(SaslMechanism)]
