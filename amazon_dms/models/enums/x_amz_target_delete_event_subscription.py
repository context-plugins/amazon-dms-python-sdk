from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEventSubscription(str, Enum):
    AMAZON_DM_SV20160101_DELETE_EVENT_SUBSCRIPTION = "AmazonDMSv20160101.DeleteEventSubscription"

    __str__ = str.__str__


XAmzTargetDeleteEventSubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEventSubscription | str, open_enum_validator(XAmzTargetDeleteEventSubscription)
]
