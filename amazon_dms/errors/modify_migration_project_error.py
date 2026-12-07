from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyMigrationProjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyMigrationProjectError:
    def map(self, status_code: int, content: bytes) -> ModifyMigrationProjectErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_migration_project_error_mapper: Final[
    ErrorMapper[ModifyMigrationProjectErrorBody]
] = _ModifyMigrationProjectError()
