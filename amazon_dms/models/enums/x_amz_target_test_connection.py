from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestConnection(str, Enum):
    AMAZON_DM_SV20160101_TEST_CONNECTION = "AmazonDMSv20160101.TestConnection"

    __str__ = str.__str__


XAmzTargetTestConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetTestConnection | str, open_enum_validator(XAmzTargetTestConnection)
]
