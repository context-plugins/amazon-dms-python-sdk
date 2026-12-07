from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopReplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopReplicationError:
    def map(self, status_code: int, content: bytes) -> StopReplicationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_replication_error_mapper: Final[ErrorMapper[StopReplicationErrorBody]] = _StopReplicationError()
