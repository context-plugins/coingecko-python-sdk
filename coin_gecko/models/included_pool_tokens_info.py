from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes_included_pool_tokens_info import AttributesIncludedPoolTokensInfo, AttributesIncludedPoolTokensInfoDict


class IncludedPoolTokensInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    attributes: Optional[AttributesIncludedPoolTokensInfo] = UNSET


class IncludedPoolTokensInfoDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    attributes: NotRequired[AttributesIncludedPoolTokensInfoDict]
