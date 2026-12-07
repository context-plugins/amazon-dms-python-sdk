from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationInstance2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationInstance2Error:
    def map(self, status_code: int, content: bytes) -> CreateReplicationInstance2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_instance2_error_mapper: Final[
    ErrorMapper[CreateReplicationInstance2ErrorBody]
] = _CreateReplicationInstance2Error()
