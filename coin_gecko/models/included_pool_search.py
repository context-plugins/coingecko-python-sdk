from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes_with_symbol_with_coingecko_asset_platform_id import (
    AttributesWithSymbolWithCoingeckoAssetPlatformId,
    AttributesWithSymbolWithCoingeckoAssetPlatformIdDict,
)


class IncludedPoolSearch(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    attributes: Optional[AttributesWithSymbolWithCoingeckoAssetPlatformId] = UNSET


class IncludedPoolSearchDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    attributes: NotRequired[AttributesWithSymbolWithCoingeckoAssetPlatformIdDict]
