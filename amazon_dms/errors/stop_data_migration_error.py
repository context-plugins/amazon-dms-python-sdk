from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopDataMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopDataMigrationError:
    def map(self, status_code: int, content: bytes) -> StopDataMigrationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_data_migration_error_mapper: Final[ErrorMapper[StopDataMigrationErrorBody]] = _StopDataMigrationError()
