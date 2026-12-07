from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelChildrenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelChildrenError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelChildrenErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_children_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelChildrenErrorBody]
] = _DescribeMetadataModelChildrenError()
