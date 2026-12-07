from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTaskIndividualAssessmentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTaskIndividualAssessmentsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTaskIndividualAssessmentsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_task_individual_assessments_error_mapper: Final[
    ErrorMapper[DescribeReplicationTaskIndividualAssessmentsErrorBody]
] = _DescribeReplicationTaskIndividualAssessmentsError()
