from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpointSettings(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_SETTINGS = "AmazonDMSv20160101.DescribeEndpointSettings"

    __str__ = str.__str__


XAmzTargetDescribeEndpointSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpointSettings | str, open_enum_validator(XAmzTargetDescribeEndpointSettings)
]
