from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConnection(str, Enum):
    AMAZON_DM_SV20160101_DELETE_CONNECTION = "AmazonDMSv20160101.DeleteConnection"

    __str__ = str.__str__


XAmzTargetDeleteConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConnection | str, open_enum_validator(XAmzTargetDeleteConnection)
]
