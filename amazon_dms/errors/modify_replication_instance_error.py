from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationInstanceError:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_instance_error_mapper: Final[
    ErrorMapper[ModifyReplicationInstanceErrorBody]
] = _ModifyReplicationInstanceError()
