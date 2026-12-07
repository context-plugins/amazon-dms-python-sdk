from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationTaskError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_task_error_mapper: Final[ErrorMapper[CreateReplicationTaskErrorBody]] = _CreateReplicationTaskError()
