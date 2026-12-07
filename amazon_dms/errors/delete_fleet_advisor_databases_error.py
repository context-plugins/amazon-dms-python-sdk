from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteFleetAdvisorDatabasesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteFleetAdvisorDatabasesError:
    def map(self, status_code: int, content: bytes) -> DeleteFleetAdvisorDatabasesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_fleet_advisor_databases_error_mapper: Final[
    ErrorMapper[DeleteFleetAdvisorDatabasesErrorBody]
] = _DeleteFleetAdvisorDatabasesError()
