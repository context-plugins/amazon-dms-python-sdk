from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replications_error_mapper: Final[ErrorMapper[DescribeReplicationsErrorBody]] = _DescribeReplicationsError()
