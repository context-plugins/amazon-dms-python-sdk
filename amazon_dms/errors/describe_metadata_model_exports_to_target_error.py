from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelExportsToTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelExportsToTargetError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelExportsToTargetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_exports_to_target_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelExportsToTargetErrorBody]
] = _DescribeMetadataModelExportsToTargetError()
