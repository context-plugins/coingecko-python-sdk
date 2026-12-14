from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_token_info_recently_updated import DataTokenInfoRecentlyUpdated, DataTokenInfoRecentlyUpdatedDict
from .included_token_info_recently_updated import IncludedTokenInfoRecentlyUpdated, IncludedTokenInfoRecentlyUpdatedDict


class TokenInfoRecentlyUpdated(SdkBaseModel):
    data: list[DataTokenInfoRecentlyUpdated]
    included: Optional[list[IncludedTokenInfoRecentlyUpdated]] = UNSET
    """Included network data, present when include=network is specified"""


class TokenInfoRecentlyUpdatedDict(TypedDict):
    data: list[DataTokenInfoRecentlyUpdatedDict]
    included: NotRequired[list[IncludedTokenInfoRecentlyUpdatedDict]]
