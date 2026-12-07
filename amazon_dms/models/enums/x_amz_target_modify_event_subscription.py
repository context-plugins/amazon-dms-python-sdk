from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyEventSubscription(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_EVENT_SUBSCRIPTION = "AmazonDMSv20160101.ModifyEventSubscription"

    __str__ = str.__str__


XAmzTargetModifyEventSubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetModifyEventSubscription | str, open_enum_validator(XAmzTargetModifyEventSubscription)
]
