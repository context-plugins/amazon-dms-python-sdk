from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationSubnetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationSubnetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationSubnetGroupsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_subnet_groups_error_mapper: Final[
    ErrorMapper[DescribeReplicationSubnetGroupsErrorBody]
] = _DescribeReplicationSubnetGroupsError()
