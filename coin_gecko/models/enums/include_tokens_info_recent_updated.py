from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeTokensInfoRecentUpdated(str, Enum):
    NETWORK = "network"

    __str__ = str.__str__


IncludeTokensInfoRecentUpdatedOrStr: TypeAlias = Annotated[
    IncludeTokensInfoRecentUpdated | str, open_enum_validator(IncludeTokensInfoRecentUpdated)
]
