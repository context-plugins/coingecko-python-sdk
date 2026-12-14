from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .base_token import BaseToken, BaseTokenDict
from .dex import Dex, DexDict
from .network import Network, NetworkDict
from .quote_token import QuoteToken, QuoteTokenDict


class RelationshipsWithNetwork(SdkBaseModel):
    """Related resources"""

    base_token: Optional[BaseToken] = UNSET
    quote_token: Optional[QuoteToken] = UNSET
    network: Optional[Network] = UNSET
    dex: Optional[Dex] = UNSET


class RelationshipsWithNetworkDict(TypedDict):
    base_token: NotRequired[BaseTokenDict]
    quote_token: NotRequired[QuoteTokenDict]
    network: NotRequired[NetworkDict]
    dex: NotRequired[DexDict]
