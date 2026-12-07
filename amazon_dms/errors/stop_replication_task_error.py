from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopReplicationTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopReplicationTaskError:
    def map(self, status_code: int, content: bytes) -> StopReplicationTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_replication_task_error_mapper: Final[ErrorMapper[StopReplicationTaskErrorBody]] = _StopReplicationTaskError()
