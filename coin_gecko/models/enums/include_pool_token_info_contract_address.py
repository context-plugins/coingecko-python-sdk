from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludePoolTokenInfoContractAddress(str, Enum):
    POOL = "pool"

    __str__ = str.__str__


IncludePoolTokenInfoContractAddressOrStr: TypeAlias = Annotated[
    IncludePoolTokenInfoContractAddress | str, open_enum_validator(IncludePoolTokenInfoContractAddress)
]
