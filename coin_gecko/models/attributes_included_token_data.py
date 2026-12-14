from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .price_change_percentage_attributes import PriceChangePercentageAttributes, PriceChangePercentageAttributesDict
from .transactions_attributes import TransactionsAttributes, TransactionsAttributesDict
from .volume_usd_variant_oassus import VolumeUsdVariantOassus, VolumeUsdVariantOassusDict


class AttributesIncludedTokenData(SdkBaseModel):
    base_token_price_usd: Optional[str] = UNSET
    base_token_price_native_currency: Optional[str] = UNSET
    quote_token_price_usd: Optional[str] = UNSET
    quote_token_price_native_currency: Optional[str] = UNSET
    base_token_price_quote_token: Optional[str] = UNSET
    quote_token_price_base_token: Optional[str] = UNSET
    address: Optional[str] = UNSET
    name: Optional[str] = UNSET
    pool_created_at: Optional[str] = UNSET
    token_price_usd: Optional[str] = UNSET
    fdv_usd: OptionalNullable[str] = UNSET
    market_cap_usd: OptionalNullable[str] = UNSET
    price_change_percentage: Optional[PriceChangePercentageAttributes] = UNSET
    transactions: Optional[TransactionsAttributes] = UNSET
    volume_usd: Optional[VolumeUsdVariantOassus] = UNSET
    reserve_in_usd: Optional[str] = UNSET
    last_trade_timestamp: Optional[str] = UNSET


class AttributesIncludedTokenDataDict(TypedDict):
    base_token_price_usd: NotRequired[str]
    base_token_price_native_currency: NotRequired[str]
    quote_token_price_usd: NotRequired[str]
    quote_token_price_native_currency: NotRequired[str]
    base_token_price_quote_token: NotRequired[str]
    quote_token_price_base_token: NotRequired[str]
    address: NotRequired[str]
    name: NotRequired[str]
    pool_created_at: NotRequired[str]
    token_price_usd: NotRequired[str]
    fdv_usd: NotRequired[str | None]
    market_cap_usd: NotRequired[str | None]
    price_change_percentage: NotRequired[PriceChangePercentageAttributesDict]
    transactions: NotRequired[TransactionsAttributesDict]
    volume_usd: NotRequired[VolumeUsdVariantOassusDict]
    reserve_in_usd: NotRequired[str]
    last_trade_timestamp: NotRequired[str]
