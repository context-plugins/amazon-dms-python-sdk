from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEndpoint(str, Enum):
    AMAZON_DM_SV20160101_DELETE_ENDPOINT = "AmazonDMSv20160101.DeleteEndpoint"

    __str__ = str.__str__


XAmzTargetDeleteEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEndpoint | str, open_enum_validator(XAmzTargetDeleteEndpoint)
]
