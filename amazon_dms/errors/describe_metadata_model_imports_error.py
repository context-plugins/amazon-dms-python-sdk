from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelImportsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelImportsError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelImportsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_imports_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelImportsErrorBody]
] = _DescribeMetadataModelImportsError()
