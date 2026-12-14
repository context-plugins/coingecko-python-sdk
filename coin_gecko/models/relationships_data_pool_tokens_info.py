from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pool_relationships import PoolRelationships, PoolRelationshipsDict


class RelationshipsDataPoolTokensInfo(SdkBaseModel):
    pool: Optional[PoolRelationships] = UNSET


class RelationshipsDataPoolTokensInfoDict(TypedDict):
    pool: NotRequired[PoolRelationshipsDict]
