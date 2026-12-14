from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MarketTickerExchangesId(SdkBaseModel):
    """Exchange information"""

    name: Optional[str] = UNSET
    """Exchange name"""

    identifier: Optional[str] = UNSET
    """Exchange identifier"""

    has_trading_incentive: Optional[bool] = UNSET
    """Exchange trading incentive"""


class MarketTickerExchangesIdDict(TypedDict):
    name: NotRequired[str]
    identifier: NotRequired[str]
    has_trading_incentive: NotRequired[bool]
