from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationInstance2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationInstance2Error:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationInstance2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_instance2_error_mapper: Final[
    ErrorMapper[DeleteReplicationInstance2ErrorBody]
] = _DeleteReplicationInstance2Error()
