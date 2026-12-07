from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMigrationProjectsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMigrationProjectsError:
    def map(self, status_code: int, content: bytes) -> DescribeMigrationProjectsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_migration_projects_error_mapper: Final[
    ErrorMapper[DescribeMigrationProjectsErrorBody]
] = _DescribeMigrationProjectsError()
