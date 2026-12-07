from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MoveReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MoveReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> MoveReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


move_replication_task2_error_mapper: Final[ErrorMapper[MoveReplicationTask2ErrorBody]] = _MoveReplicationTask2Error()
