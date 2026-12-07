from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationTaskAssessmentRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationTaskAssessmentRunError:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationTaskAssessmentRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_task_assessment_run_error_mapper: Final[
    ErrorMapper[DeleteReplicationTaskAssessmentRunErrorBody]
] = _DeleteReplicationTaskAssessmentRunError()
