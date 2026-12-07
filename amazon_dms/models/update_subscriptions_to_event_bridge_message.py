from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSubscriptionsToEventBridgeMessage(SdkBaseModel):
    force_move: Optional[bool] = Field(default=UNSET, alias="ForceMove")
    """When set to true, this operation migrates DMS subscriptions for Amazon SNS notifications no matter what your
    replication instance version is. If not set or set to false, this operation runs only when all your replication
    instances are from DMS version 3.4.5 or higher."""


class UpdateSubscriptionsToEventBridgeMessageDict(TypedDict):
    force_move: NotRequired[bool]
