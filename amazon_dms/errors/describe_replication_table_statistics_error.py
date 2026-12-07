from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationTableStatisticsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationTableStatisticsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationTableStatisticsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_table_statistics_error_mapper: Final[
    ErrorMapper[DescribeReplicationTableStatisticsErrorBody]
] = _DescribeReplicationTableStatisticsError()
