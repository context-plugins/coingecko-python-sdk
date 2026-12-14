from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_with_id import DataWithId, DataWithIdDict


class PoolRelationships(SdkBaseModel):
    data: Optional[DataWithId] = UNSET


class PoolRelationshipsDict(TypedDict):
    data: NotRequired[DataWithIdDict]
