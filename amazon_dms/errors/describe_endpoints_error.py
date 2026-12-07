from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEndpointsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEndpointsError:
    def map(self, status_code: int, content: bytes) -> DescribeEndpointsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_endpoints_error_mapper: Final[ErrorMapper[DescribeEndpointsErrorBody]] = _DescribeEndpointsError()
