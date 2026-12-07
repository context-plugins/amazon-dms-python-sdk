from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestConnectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestConnectionError:
    def map(self, status_code: int, content: bytes) -> TestConnectionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_connection_error_mapper: Final[ErrorMapper[TestConnectionErrorBody]] = _TestConnectionError()
