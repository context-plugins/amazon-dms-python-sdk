from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetAdvisorSchemasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetAdvisorSchemasError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetAdvisorSchemasErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_advisor_schemas_error_mapper: Final[
    ErrorMapper[DescribeFleetAdvisorSchemasErrorBody]
] = _DescribeFleetAdvisorSchemasError()
