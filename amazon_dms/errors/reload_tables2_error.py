from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReloadTables2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReloadTables2Error:
    def map(self, status_code: int, content: bytes) -> ReloadTables2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reload_tables2_error_mapper: Final[ErrorMapper[ReloadTables2ErrorBody]] = _ReloadTables2Error()
