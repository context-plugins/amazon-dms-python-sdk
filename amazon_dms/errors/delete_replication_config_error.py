from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationConfigError:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_config_error_mapper: Final[
    ErrorMapper[DeleteReplicationConfigErrorBody]
] = _DeleteReplicationConfigError()
