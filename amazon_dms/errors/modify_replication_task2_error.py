from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_task2_error_mapper: Final[
    ErrorMapper[ModifyReplicationTask2ErrorBody]
] = _ModifyReplicationTask2Error()
