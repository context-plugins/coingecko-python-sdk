from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .included_multi_token_data import IncludedMultiTokenData, IncludedMultiTokenDataDict
from .token_item import TokenItem, TokenItemDict


class MultiTokenData(SdkBaseModel):
    data: list[TokenItem]
    included: Optional[list[IncludedMultiTokenData]] = UNSET
    """Included top pool data, present when include=top_pools is specified"""


class MultiTokenDataDict(TypedDict):
    data: list[TokenItemDict]
    included: NotRequired[list[IncludedMultiTokenDataDict]]
