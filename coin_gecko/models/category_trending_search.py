from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_category import DataCategory, DataCategoryDict


class CategoryTrendingSearch(SdkBaseModel):
    id: int
    """Category ID"""

    name: str
    """Category name"""

    top_3_coins_images: list[str]
    """Top 3 coins image URLs in the category"""

    market_cap_1h_change: float
    """Category market cap 1 hour change"""

    slug: str
    """Category web slug"""

    coins_count: str
    """Number of coins in the category"""

    data: DataCategory


class CategoryTrendingSearchDict(TypedDict):
    id: int
    name: str
    top_3_coins_images: list[str]
    market_cap_1h_change: float
    slug: str
    coins_count: str
    data: DataCategoryDict
