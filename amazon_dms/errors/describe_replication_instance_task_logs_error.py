from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationInstanceTaskLogsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationInstanceTaskLogsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationInstanceTaskLogsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_instance_task_logs_error_mapper: Final[
    ErrorMapper[DescribeReplicationInstanceTaskLogsErrorBody]
] = _DescribeReplicationInstanceTaskLogsError()
