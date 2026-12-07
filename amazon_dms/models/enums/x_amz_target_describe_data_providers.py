from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDataProviders(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_DATA_PROVIDERS = "AmazonDMSv20160101.DescribeDataProviders"

    __str__ = str.__str__


XAmzTargetDescribeDataProvidersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDataProviders | str, open_enum_validator(XAmzTargetDescribeDataProviders)
]
