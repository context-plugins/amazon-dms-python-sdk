from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTaskAssessmentRunsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTaskAssessmentRunsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTaskAssessmentRunsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_task_assessment_runs_error_mapper: Final[
    ErrorMapper[DescribeReplicationTaskAssessmentRunsErrorBody]
] = _DescribeReplicationTaskAssessmentRunsError()
