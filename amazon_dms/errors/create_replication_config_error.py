from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationConfigError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_config_error_mapper: Final[
    ErrorMapper[CreateReplicationConfigErrorBody]
] = _CreateReplicationConfigError()
