from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes_included_token_info_recently_updated import (
    AttributesIncludedTokenInfoRecentlyUpdated,
    AttributesIncludedTokenInfoRecentlyUpdatedDict,
)


class IncludedTokenInfoRecentlyUpdated(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    attributes: Optional[AttributesIncludedTokenInfoRecentlyUpdated] = UNSET


class IncludedTokenInfoRecentlyUpdatedDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    attributes: NotRequired[AttributesIncludedTokenInfoRecentlyUpdatedDict]
