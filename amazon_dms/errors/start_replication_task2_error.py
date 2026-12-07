from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> StartReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replication_task2_error_mapper: Final[ErrorMapper[StartReplicationTask2ErrorBody]] = _StartReplicationTask2Error()
