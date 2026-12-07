from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplicationTaskAssessmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplicationTaskAssessmentError:
    def map(self, status_code: int, content: bytes) -> StartReplicationTaskAssessmentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replication_task_assessment_error_mapper: Final[
    ErrorMapper[StartReplicationTaskAssessmentErrorBody]
] = _StartReplicationTaskAssessmentError()
