from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_pool import DataPool, DataPoolDict
from .included_pool import IncludedPool, IncludedPoolDict


class Pool(SdkBaseModel):
    data: list[DataPool]
    included: Optional[list[IncludedPool]] = UNSET
    """Included related resources, present when include parameter is specified"""


class PoolDict(TypedDict):
    data: list[DataPoolDict]
    included: NotRequired[list[IncludedPoolDict]]
