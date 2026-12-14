from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributesDataDexesList(SdkBaseModel):
    name: str
    """DEX name"""


class AttributesDataDexesListDict(TypedDict):
    name: str
