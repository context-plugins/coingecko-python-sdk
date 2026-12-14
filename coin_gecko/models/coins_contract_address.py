from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .community_data_with_telegram_channel_user_count import (
    CommunityDataWithTelegramChannelUserCount,
    CommunityDataWithTelegramChannelUserCountDict,
)
from .detail_platforms import DetailPlatforms, DetailPlatformsDict
from .developer_data_with_last4_weeks_commit_activity_series import (
    DeveloperDataWithLast4WeeksCommitActivitySeries,
    DeveloperDataWithLast4WeeksCommitActivitySeriesDict,
)
from .image_with_large import ImageWithLarge, ImageWithLargeDict
from .links import Links, LinksDict
from .market_data_with_total_value_locked import MarketDataWithTotalValueLocked, MarketDataWithTotalValueLockedDict
from .status_update import StatusUpdate, StatusUpdateDict
from .ticker_without_cost_to_move_up_usd import TickerWithoutCostToMoveUpUsd, TickerWithoutCostToMoveUpUsdDict


class CoinsContractAddress(SdkBaseModel):
    id: str
    """Coin ID"""

    symbol: str
    """Coin symbol"""

    name: str
    """Coin name"""

    web_slug: str
    """Coin web slug"""

    asset_platform_id: str | None
    """Coin asset platform ID"""

    platforms: dict[str, str]
    """Coin asset platform and contract address"""

    detail_platforms: dict[str, DetailPlatforms]
    """Detailed coin asset platform and contract address"""

    block_time_in_minutes: float
    """Blockchain block time in minutes"""

    hashing_algorithm: str | None
    """Blockchain hashing algorithm"""

    categories: list[str]
    """Coin categories"""

    preview_listing: bool
    """Preview listing coin"""

    public_notice: str | None
    """Public notice"""

    additional_notices: list[str]
    """Additional notices"""

    has_supply_breakdown: bool
    """Whether detailed supply breakdown data is available via /coins/supply_breakdown"""

    localization: Optional[dict[str, str]] = UNSET
    """Coin name localization"""

    description: dict[str, str]
    """Coin description"""

    links: Links
    """Links"""

    image: ImageWithLarge
    """Coin image URL"""

    country_origin: str
    """Country of origin"""

    genesis_date: str | None
    """Genesis date"""

    contract_address: str
    """Coin contract address"""

    sentiment_votes_up_percentage: float | None
    """Sentiment votes up percentage"""

    sentiment_votes_down_percentage: float | None
    """Sentiment votes down percentage"""

    watchlist_portfolio_users: float
    """Number of users watching this coin in portfolio"""

    market_cap_rank: int | None
    """Market cap rank"""

    market_cap_rank_with_rehypothecated: int | None
    """Market cap rank including rehypothecated tokens"""

    market_data: Optional[MarketDataWithTotalValueLocked] = UNSET
    """Market data"""

    community_data: Optional[CommunityDataWithTelegramChannelUserCount] = UNSET
    """Community data"""

    developer_data: Optional[DeveloperDataWithLast4WeeksCommitActivitySeries] = UNSET
    """Developer data"""

    status_updates: list[StatusUpdate]
    """Status updates"""

    last_updated: str
    """Last updated timestamp"""

    tickers: Optional[list[TickerWithoutCostToMoveUpUsd]] = UNSET
    """Tickers"""


class CoinsContractAddressDict(TypedDict):
    id: str
    symbol: str
    name: str
    web_slug: str
    asset_platform_id: str | None
    platforms: dict[str, str]
    detail_platforms: dict[str, DetailPlatformsDict]
    block_time_in_minutes: float
    hashing_algorithm: str | None
    categories: list[str]
    preview_listing: bool
    public_notice: str | None
    additional_notices: list[str]
    has_supply_breakdown: bool
    localization: NotRequired[dict[str, str]]
    description: dict[str, str]
    links: LinksDict
    image: ImageWithLargeDict
    country_origin: str
    genesis_date: str | None
    contract_address: str
    sentiment_votes_up_percentage: float | None
    sentiment_votes_down_percentage: float | None
    watchlist_portfolio_users: float
    market_cap_rank: int | None
    market_cap_rank_with_rehypothecated: int | None
    market_data: NotRequired[MarketDataWithTotalValueLockedDict]
    community_data: NotRequired[CommunityDataWithTelegramChannelUserCountDict]
    developer_data: NotRequired[DeveloperDataWithLast4WeeksCommitActivitySeriesDict]
    status_updates: list[StatusUpdateDict]
    last_updated: str
    tickers: NotRequired[list[TickerWithoutCostToMoveUpUsdDict]]
