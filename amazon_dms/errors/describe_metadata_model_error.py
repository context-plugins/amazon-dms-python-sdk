from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_error_mapper: Final[ErrorMapper[DescribeMetadataModelErrorBody]] = _DescribeMetadataModelError()
