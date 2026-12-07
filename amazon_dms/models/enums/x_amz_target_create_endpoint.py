from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateEndpoint(str, Enum):
    AMAZON_DM_SV20160101_CREATE_ENDPOINT = "AmazonDMSv20160101.CreateEndpoint"

    __str__ = str.__str__


XAmzTargetCreateEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetCreateEndpoint | str, open_enum_validator(XAmzTargetCreateEndpoint)
]
