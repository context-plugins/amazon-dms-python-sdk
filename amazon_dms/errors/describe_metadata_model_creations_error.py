from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelCreationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelCreationsError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelCreationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_creations_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelCreationsErrorBody]
] = _DescribeMetadataModelCreationsError()
