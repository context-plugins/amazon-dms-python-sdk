from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConversionConfiguration(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_CONVERSION_CONFIGURATION = "AmazonDMSv20160101.DescribeConversionConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeConversionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConversionConfiguration | str, open_enum_validator(XAmzTargetDescribeConversionConfiguration)
]
