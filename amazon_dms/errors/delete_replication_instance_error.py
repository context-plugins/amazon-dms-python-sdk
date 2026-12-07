from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationInstanceError:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_instance_error_mapper: Final[
    ErrorMapper[DeleteReplicationInstanceErrorBody]
] = _DeleteReplicationInstanceError()
