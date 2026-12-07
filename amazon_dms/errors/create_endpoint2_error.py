from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEndpoint2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEndpoint2Error:
    def map(self, status_code: int, content: bytes) -> CreateEndpoint2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_endpoint2_error_mapper: Final[ErrorMapper[CreateEndpoint2ErrorBody]] = _CreateEndpoint2Error()
