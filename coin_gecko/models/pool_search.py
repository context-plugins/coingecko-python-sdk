from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_pool_search import DataPoolSearch, DataPoolSearchDict
from .included_pool_search import IncludedPoolSearch, IncludedPoolSearchDict


class PoolSearch(SdkBaseModel):
    data: list[DataPoolSearch]
    included: Optional[list[IncludedPoolSearch]] = UNSET
    """Included related resources, present when include parameter is specified"""


class PoolSearchDict(TypedDict):
    data: list[DataPoolSearchDict]
    included: NotRequired[list[IncludedPoolSearchDict]]
