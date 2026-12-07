from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> CreateReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_task2_error_mapper: Final[
    ErrorMapper[CreateReplicationTask2ErrorBody]
] = _CreateReplicationTask2Error()
