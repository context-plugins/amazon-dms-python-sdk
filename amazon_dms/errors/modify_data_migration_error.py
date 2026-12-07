from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDataMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDataMigrationError:
    def map(self, status_code: int, content: bytes) -> ModifyDataMigrationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_data_migration_error_mapper: Final[ErrorMapper[ModifyDataMigrationErrorBody]] = _ModifyDataMigrationError()
