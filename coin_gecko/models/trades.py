from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_trades import DataTrades, DataTradesDict


class Trades(SdkBaseModel):
    data: list[DataTrades]


class TradesDict(TypedDict):
    data: list[DataTradesDict]
