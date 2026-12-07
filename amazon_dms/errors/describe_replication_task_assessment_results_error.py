from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTaskAssessmentResultsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTaskAssessmentResultsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTaskAssessmentResultsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_task_assessment_results_error_mapper: Final[
    ErrorMapper[DescribeReplicationTaskAssessmentResultsErrorBody]
] = _DescribeReplicationTaskAssessmentResultsError()
