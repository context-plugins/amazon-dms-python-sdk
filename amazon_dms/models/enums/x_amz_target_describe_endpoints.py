from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpoints(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ENDPOINTS = "AmazonDMSv20160101.DescribeEndpoints"

    __str__ = str.__str__


XAmzTargetDescribeEndpointsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpoints | str, open_enum_validator(XAmzTargetDescribeEndpoints)
]
