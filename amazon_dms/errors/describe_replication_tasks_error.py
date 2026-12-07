from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTasksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTasksError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTasksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_tasks_error_mapper: Final[
    ErrorMapper[DescribeReplicationTasksErrorBody]
] = _DescribeReplicationTasksError()
