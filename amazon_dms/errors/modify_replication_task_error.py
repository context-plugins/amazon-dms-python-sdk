from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationTaskError:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_task_error_mapper: Final[ErrorMapper[ModifyReplicationTaskErrorBody]] = _ModifyReplicationTaskError()
