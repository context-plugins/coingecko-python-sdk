from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConvertedLastTickerDerivativesExchangesId(SdkBaseModel):
    """Derivative converted last price"""

    btc: Optional[str] = UNSET
    eth: Optional[str] = UNSET
    usd: Optional[str] = UNSET


class ConvertedLastTickerDerivativesExchangesIdDict(TypedDict):
    btc: NotRequired[str]
    eth: NotRequired[str]
    usd: NotRequired[str]
