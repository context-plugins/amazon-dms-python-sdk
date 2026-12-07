from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationTask2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationTask2Error:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationTask2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_task2_error_mapper: Final[
    ErrorMapper[DeleteReplicationTask2ErrorBody]
] = _DeleteReplicationTask2Error()
