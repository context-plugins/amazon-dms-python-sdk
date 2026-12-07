from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateEventSubscription(str, Enum):
    AMAZON_DM_SV20160101_CREATE_EVENT_SUBSCRIPTION = "AmazonDMSv20160101.CreateEventSubscription"

    __str__ = str.__str__


XAmzTargetCreateEventSubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateEventSubscription | str, open_enum_validator(XAmzTargetCreateEventSubscription)
]
