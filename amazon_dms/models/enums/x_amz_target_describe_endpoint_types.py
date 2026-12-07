from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpointTypes(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_TYPES = "AmazonDMSv20160101.DescribeEndpointTypes"

    __str__ = str.__str__


XAmzTargetDescribeEndpointTypesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpointTypes | str, open_enum_validator(XAmzTargetDescribeEndpointTypes)
]
