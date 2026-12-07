from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteReplicationSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteReplicationSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteReplicationSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_replication_subnet_group_error_mapper: Final[
    ErrorMapper[DeleteReplicationSubnetGroupErrorBody]
] = _DeleteReplicationSubnetGroupError()
