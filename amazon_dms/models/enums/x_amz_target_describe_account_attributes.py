from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAccountAttributes(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ACCOUNT_ATTRIBUTES = "AmazonDMSv20160101.DescribeAccountAttributes"

    __str__ = str.__str__


XAmzTargetDescribeAccountAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAccountAttributes | str, open_enum_validator(XAmzTargetDescribeAccountAttributes)
]
