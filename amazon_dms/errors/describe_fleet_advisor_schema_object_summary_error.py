from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetAdvisorSchemaObjectSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetAdvisorSchemaObjectSummaryError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetAdvisorSchemaObjectSummaryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_advisor_schema_object_summary_error_mapper: Final[
    ErrorMapper[DescribeFleetAdvisorSchemaObjectSummaryErrorBody]
] = _DescribeFleetAdvisorSchemaObjectSummaryError()
