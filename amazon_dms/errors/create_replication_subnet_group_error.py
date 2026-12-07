from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_subnet_group_error_mapper: Final[
    ErrorMapper[CreateReplicationSubnetGroupErrorBody]
] = _CreateReplicationSubnetGroupError()
