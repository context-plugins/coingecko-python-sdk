from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_token_info_recently_updated import (
    AttributesDataTokenInfoRecentlyUpdated,
    AttributesDataTokenInfoRecentlyUpdatedDict,
)
from .relationships_data import RelationshipsData, RelationshipsDataDict


class DataTokenInfoRecentlyUpdated(SdkBaseModel):
    id: str
    """Token identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataTokenInfoRecentlyUpdated
    relationships: RelationshipsData


class DataTokenInfoRecentlyUpdatedDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataTokenInfoRecentlyUpdatedDict
    relationships: RelationshipsDataDict
