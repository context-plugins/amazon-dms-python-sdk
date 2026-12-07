from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSubscriptionsToEventBridgeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSubscriptionsToEventBridgeError:
    def map(self, status_code: int, content: bytes) -> UpdateSubscriptionsToEventBridgeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_subscriptions_to_event_bridge_error_mapper: Final[
    ErrorMapper[UpdateSubscriptionsToEventBridgeErrorBody]
] = _UpdateSubscriptionsToEventBridgeError()
