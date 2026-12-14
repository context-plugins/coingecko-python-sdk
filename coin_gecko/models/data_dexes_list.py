from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_dexes_list import AttributesDataDexesList, AttributesDataDexesListDict


class DataDexesList(SdkBaseModel):
    id: str
    """DEX identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataDexesList


class DataDexesListDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataDexesListDict
