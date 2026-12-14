from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_pool_tokens_info import DataPoolTokensInfo, DataPoolTokensInfoDict
from .included_pool_tokens_info import IncludedPoolTokensInfo, IncludedPoolTokensInfoDict


class PoolTokensInfo(SdkBaseModel):
    data: list[DataPoolTokensInfo]
    included: Optional[list[IncludedPoolTokensInfo]] = UNSET
    """Included pool data, present when include=pool is specified"""


class PoolTokensInfoDict(TypedDict):
    data: list[DataPoolTokensInfoDict]
    included: NotRequired[list[IncludedPoolTokensInfoDict]]
