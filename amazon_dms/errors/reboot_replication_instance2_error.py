from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootReplicationInstance2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootReplicationInstance2Error:
    def map(self, status_code: int, content: bytes) -> RebootReplicationInstance2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_replication_instance2_error_mapper: Final[
    ErrorMapper[RebootReplicationInstance2ErrorBody]
] = _RebootReplicationInstance2Error()
