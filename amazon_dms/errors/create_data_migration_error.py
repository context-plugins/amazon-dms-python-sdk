from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDataMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDataMigrationError:
    def map(self, status_code: int, content: bytes) -> CreateDataMigrationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_data_migration_error_mapper: Final[ErrorMapper[CreateDataMigrationErrorBody]] = _CreateDataMigrationError()
