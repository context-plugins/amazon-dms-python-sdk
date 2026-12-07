from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplicationTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplicationTaskError:
    def map(self, status_code: int, content: bytes) -> StartReplicationTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replication_task_error_mapper: Final[ErrorMapper[StartReplicationTaskErrorBody]] = _StartReplicationTaskError()
