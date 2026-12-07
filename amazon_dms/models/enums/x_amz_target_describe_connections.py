from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConnections(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_CONNECTIONS = "AmazonDMSv20160101.DescribeConnections"

    __str__ = str.__str__


XAmzTargetDescribeConnectionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConnections | str, open_enum_validator(XAmzTargetDescribeConnections)
]
