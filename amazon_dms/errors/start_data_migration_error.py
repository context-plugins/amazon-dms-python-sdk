from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartDataMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartDataMigrationError:
    def map(self, status_code: int, content: bytes) -> StartDataMigrationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_data_migration_error_mapper: Final[ErrorMapper[StartDataMigrationErrorBody]] = _StartDataMigrationError()
