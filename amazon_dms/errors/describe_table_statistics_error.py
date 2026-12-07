from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTableStatisticsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTableStatisticsError:
    def map(self, status_code: int, content: bytes) -> DescribeTableStatisticsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_table_statistics_error_mapper: Final[
    ErrorMapper[DescribeTableStatisticsErrorBody]
] = _DescribeTableStatisticsError()
