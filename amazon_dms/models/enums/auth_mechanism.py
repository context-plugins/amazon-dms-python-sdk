from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthMechanism(str, Enum):
    """The authentication mechanism you use to access the MongoDB source endpoint. For the default value, in MongoDB
    version 2.x, "default" is "mongodb_cr". For MongoDB version 3.x or later, "default" is "scram_sha_1". This setting
    isn't used when AuthType is set to "no"."""

    DEFAULT = "default"
    MONGODB_CR = "mongodb_cr"
    SCRAM_SHA_1 = "scram_sha_1"

    __str__ = str.__str__


AuthMechanismOrStr: TypeAlias = Annotated[AuthMechanism | str, open_enum_validator(AuthMechanism)]
