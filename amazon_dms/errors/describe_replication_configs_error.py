from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationConfigsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationConfigsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationConfigsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_configs_error_mapper: Final[
    ErrorMapper[DescribeReplicationConfigsErrorBody]
] = _DescribeReplicationConfigsError()
