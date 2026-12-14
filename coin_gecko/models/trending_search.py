from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .category_trending_search import CategoryTrendingSearch, CategoryTrendingSearchDict
from .coin_trending_search import CoinTrendingSearch, CoinTrendingSearchDict
from .nft_trending_search import NftTrendingSearch, NftTrendingSearchDict


class TrendingSearch(SdkBaseModel):
    coins: list[CoinTrendingSearch]
    nfts: list[NftTrendingSearch]
    categories: list[CategoryTrendingSearch]


class TrendingSearchDict(TypedDict):
    coins: list[CoinTrendingSearchDict]
    nfts: list[NftTrendingSearchDict]
    categories: list[CategoryTrendingSearchDict]
