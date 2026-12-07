from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRefreshSchemasStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRefreshSchemasStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeRefreshSchemasStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_refresh_schemas_status_error_mapper: Final[
    ErrorMapper[DescribeRefreshSchemasStatusErrorBody]
] = _DescribeRefreshSchemasStatusError()
