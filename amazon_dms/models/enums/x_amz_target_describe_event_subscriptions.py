from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventSubscriptions(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_EVENT_SUBSCRIPTIONS = "AmazonDMSv20160101.DescribeEventSubscriptions"

    __str__ = str.__str__


XAmzTargetDescribeEventSubscriptionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventSubscriptions | str, open_enum_validator(XAmzTargetDescribeEventSubscriptions)
]
