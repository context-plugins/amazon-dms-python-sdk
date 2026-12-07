from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyEndpoint2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyEndpoint2Error:
    def map(self, status_code: int, content: bytes) -> ModifyEndpoint2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_endpoint2_error_mapper: Final[ErrorMapper[ModifyEndpoint2ErrorBody]] = _ModifyEndpoint2Error()
