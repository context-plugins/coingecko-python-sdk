from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes_included_multi_token_data import AttributesIncludedMultiTokenData, AttributesIncludedMultiTokenDataDict
from .relationships_included import RelationshipsIncluded, RelationshipsIncludedDict


class IncludedMultiTokenData(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    attributes: Optional[AttributesIncludedMultiTokenData] = UNSET
    relationships: Optional[RelationshipsIncluded] = UNSET


class IncludedMultiTokenDataDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    attributes: NotRequired[AttributesIncludedMultiTokenDataDict]
    relationships: NotRequired[RelationshipsIncludedDict]
