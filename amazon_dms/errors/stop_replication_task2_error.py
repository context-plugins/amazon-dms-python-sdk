from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> StopReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_replication_task2_error_mapper: Final[ErrorMapper[StopReplicationTask2ErrorBody]] = _StopReplicationTask2Error()
