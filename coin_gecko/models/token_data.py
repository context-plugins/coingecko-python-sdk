from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .included_token_data import IncludedTokenData, IncludedTokenDataDict
from .token_item import TokenItem, TokenItemDict


class TokenData(SdkBaseModel):
    data: TokenItem
    included: Optional[list[IncludedTokenData]] = UNSET
    """Included top pool data, present when include=top_pools is specified"""


class TokenDataDict(TypedDict):
    data: TokenItemDict
    included: NotRequired[list[IncludedTokenDataDict]]
