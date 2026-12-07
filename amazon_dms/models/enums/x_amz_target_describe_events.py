from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEvents(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_EVENTS = "AmazonDMSv20160101.DescribeEvents"

    __str__ = str.__str__


XAmzTargetDescribeEventsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEvents | str, open_enum_validator(XAmzTargetDescribeEvents)
]
