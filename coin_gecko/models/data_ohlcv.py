from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_ohlcv import AttributesDataOhlcv, AttributesDataOhlcvDict


class DataOhlcv(SdkBaseModel):
    id: str
    """Request ID"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataOhlcv


class DataOhlcvDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataOhlcvDict
