from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSubscriptionsToEventBridgeResponse(SdkBaseModel):
    result: Optional[str] = Field(default=UNSET, alias="Result")
    """A string that indicates how many event subscriptions were migrated and how many remain to be migrated."""


class UpdateSubscriptionsToEventBridgeResponseDict(TypedDict):
    result: NotRequired[str]
