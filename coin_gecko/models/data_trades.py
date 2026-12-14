from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data import AttributesData, AttributesDataDict


class DataTrades(SdkBaseModel):
    id: str
    """Trade identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesData


class DataTradesDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataDict
