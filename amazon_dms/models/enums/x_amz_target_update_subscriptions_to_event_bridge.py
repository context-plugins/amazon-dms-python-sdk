from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSubscriptionsToEventBridge(str, Enum):
    AMAZON_DM_SV20160101_UPDATE_SUBSCRIPTIONS_TO_EVENT_BRIDGE = "AmazonDMSv20160101.UpdateSubscriptionsToEventBridge"

    __str__ = str.__str__


XAmzTargetUpdateSubscriptionsToEventBridgeOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSubscriptionsToEventBridge | str, open_enum_validator(XAmzTargetUpdateSubscriptionsToEventBridge)
]
