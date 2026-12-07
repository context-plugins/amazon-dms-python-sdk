from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_subnet_group_error_mapper: Final[
    ErrorMapper[ModifyReplicationSubnetGroupErrorBody]
] = _ModifyReplicationSubnetGroupError()
