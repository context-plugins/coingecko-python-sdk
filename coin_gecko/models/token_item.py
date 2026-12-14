from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_token_item import AttributesTokenItem, AttributesTokenItemDict
from .relationships_token_item import RelationshipsTokenItem, RelationshipsTokenItemDict


class TokenItem(SdkBaseModel):
    id: str
    """Token identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesTokenItem
    relationships: RelationshipsTokenItem


class TokenItemDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesTokenItemDict
    relationships: RelationshipsTokenItemDict
