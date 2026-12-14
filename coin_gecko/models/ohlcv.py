from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_ohlcv import DataOhlcv, DataOhlcvDict
from .meta import Meta, MetaDict


class Ohlcv(SdkBaseModel):
    data: DataOhlcv
    meta: Meta


class OhlcvDict(TypedDict):
    data: DataOhlcvDict
    meta: MetaDict
