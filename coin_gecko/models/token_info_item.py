from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_with_symbol import AttributesWithSymbol, AttributesWithSymbolDict


class TokenInfoItem(SdkBaseModel):
    id: str
    """Token identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesWithSymbol


class TokenInfoItemDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesWithSymbolDict
