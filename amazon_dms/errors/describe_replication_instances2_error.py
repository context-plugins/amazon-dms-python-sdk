from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationInstances2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationInstances2Error:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationInstances2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_instances2_error_mapper: Final[
    ErrorMapper[DescribeReplicationInstances2ErrorBody]
] = _DescribeReplicationInstances2Error()
