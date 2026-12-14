from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .top_pools import TopPools, TopPoolsDict


class RelationshipsTokenItem(SdkBaseModel):
    top_pools: Optional[TopPools] = UNSET


class RelationshipsTokenItemDict(TypedDict):
    top_pools: NotRequired[TopPoolsDict]
