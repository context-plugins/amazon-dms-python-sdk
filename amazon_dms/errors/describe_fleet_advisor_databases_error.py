from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetAdvisorDatabasesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetAdvisorDatabasesError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetAdvisorDatabasesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_advisor_databases_error_mapper: Final[
    ErrorMapper[DescribeFleetAdvisorDatabasesErrorBody]
] = _DescribeFleetAdvisorDatabasesError()
