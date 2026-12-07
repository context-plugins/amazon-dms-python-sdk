from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationInstanceError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_instance_error_mapper: Final[
    ErrorMapper[CreateReplicationInstanceErrorBody]
] = _CreateReplicationInstanceError()
