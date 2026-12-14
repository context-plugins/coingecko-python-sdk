from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes_included_token_data import AttributesIncludedTokenData, AttributesIncludedTokenDataDict
from .relationships_included import RelationshipsIncluded, RelationshipsIncludedDict


class IncludedTokenData(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    attributes: Optional[AttributesIncludedTokenData] = UNSET
    relationships: Optional[RelationshipsIncluded] = UNSET


class IncludedTokenDataDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    attributes: NotRequired[AttributesIncludedTokenDataDict]
    relationships: NotRequired[RelationshipsIncludedDict]
