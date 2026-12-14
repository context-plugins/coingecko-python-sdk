from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item import Item, ItemDict


class CoinTrendingSearch(SdkBaseModel):
    item: Item


class CoinTrendingSearchDict(TypedDict):
    item: ItemDict
