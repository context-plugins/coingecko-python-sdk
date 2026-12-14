from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_with_id import DataWithId, DataWithIdDict


class TopPools(SdkBaseModel):
    data: Optional[list[DataWithId]] = UNSET


class TopPoolsDict(TypedDict):
    data: NotRequired[list[DataWithIdDict]]
