from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteFleetAdvisorCollectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteFleetAdvisorCollectorError:
    def map(self, status_code: int, content: bytes) -> DeleteFleetAdvisorCollectorErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_fleet_advisor_collector_error_mapper: Final[
    ErrorMapper[DeleteFleetAdvisorCollectorErrorBody]
] = _DeleteFleetAdvisorCollectorError()
