from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTasks2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTasks2Error:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTasks2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_tasks2_error_mapper: Final[
    ErrorMapper[DescribeReplicationTasks2ErrorBody]
] = _DescribeReplicationTasks2Error()
