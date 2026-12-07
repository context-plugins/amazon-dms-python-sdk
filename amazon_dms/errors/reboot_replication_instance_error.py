from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootReplicationInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootReplicationInstanceError:
    def map(self, status_code: int, content: bytes) -> RebootReplicationInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_replication_instance_error_mapper: Final[
    ErrorMapper[RebootReplicationInstanceErrorBody]
] = _RebootReplicationInstanceError()
