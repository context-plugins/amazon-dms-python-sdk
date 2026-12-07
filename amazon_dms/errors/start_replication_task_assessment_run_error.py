from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplicationTaskAssessmentRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplicationTaskAssessmentRunError:
    def map(self, status_code: int, content: bytes) -> StartReplicationTaskAssessmentRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replication_task_assessment_run_error_mapper: Final[
    ErrorMapper[StartReplicationTaskAssessmentRunErrorBody]
] = _StartReplicationTaskAssessmentRunError()
