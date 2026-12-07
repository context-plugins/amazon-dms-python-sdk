from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplicationError:
    def map(self, status_code: int, content: bytes) -> StartReplicationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replication_error_mapper: Final[ErrorMapper[StartReplicationErrorBody]] = _StartReplicationError()
