from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateFleetAdvisorCollectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateFleetAdvisorCollectorError:
    def map(self, status_code: int, content: bytes) -> CreateFleetAdvisorCollectorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_fleet_advisor_collector_error_mapper: Final[
    ErrorMapper[CreateFleetAdvisorCollectorErrorBody]
] = _CreateFleetAdvisorCollectorError()
