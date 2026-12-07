from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReloadReplicationTablesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReloadReplicationTablesError:
    def map(self, status_code: int, content: bytes) -> ReloadReplicationTablesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reload_replication_tables_error_mapper: Final[
    ErrorMapper[ReloadReplicationTablesErrorBody]
] = _ReloadReplicationTablesError()
