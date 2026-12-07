from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventCategories(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_EVENT_CATEGORIES = "AmazonDMSv20160101.DescribeEventCategories"

    __str__ = str.__str__


XAmzTargetDescribeEventCategoriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventCategories | str, open_enum_validator(XAmzTargetDescribeEventCategories)
]
