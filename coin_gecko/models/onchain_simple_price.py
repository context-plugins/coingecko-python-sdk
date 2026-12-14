from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_onchain_simple_price import DataOnchainSimplePrice, DataOnchainSimplePriceDict


class OnchainSimplePrice(SdkBaseModel):
    data: DataOnchainSimplePrice


class OnchainSimplePriceDict(TypedDict):
    data: DataOnchainSimplePriceDict
