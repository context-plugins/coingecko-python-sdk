from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributesDataOhlcv(SdkBaseModel):
    ohlcv_list: list[list[float]]
    """OHLCV data as [timestamp, open, high, low, close, volume] arrays"""


class AttributesDataOhlcvDict(TypedDict):
    ohlcv_list: list[list[float]]
