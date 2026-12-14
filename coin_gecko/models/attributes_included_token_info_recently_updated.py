from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributesIncludedTokenInfoRecentlyUpdated(SdkBaseModel):
    name: Optional[str] = UNSET
    coingecko_asset_platform_id: Optional[str] = UNSET


class AttributesIncludedTokenInfoRecentlyUpdatedDict(TypedDict):
    name: NotRequired[str]
    coingecko_asset_platform_id: NotRequired[str]
