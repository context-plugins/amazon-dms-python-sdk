from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEndpoint2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEndpoint2Error:
    def map(self, status_code: int, content: bytes) -> DeleteEndpoint2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_endpoint2_error_mapper: Final[ErrorMapper[DeleteEndpoint2ErrorBody]] = _DeleteEndpoint2Error()
