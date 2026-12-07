from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDataMigrationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDataMigrationsError:
    def map(self, status_code: int, content: bytes) -> DescribeDataMigrationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_data_migrations_error_mapper: Final[
    ErrorMapper[DescribeDataMigrationsErrorBody]
] = _DescribeDataMigrationsError()
