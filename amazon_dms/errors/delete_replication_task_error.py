from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationTaskError:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_task_error_mapper: Final[ErrorMapper[DeleteReplicationTaskErrorBody]] = _DeleteReplicationTaskError()
