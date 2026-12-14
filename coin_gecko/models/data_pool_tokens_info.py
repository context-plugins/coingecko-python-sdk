from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_with_symbol import AttributesWithSymbol, AttributesWithSymbolDict
from .relationships_data_pool_tokens_info import RelationshipsDataPoolTokensInfo, RelationshipsDataPoolTokensInfoDict


class DataPoolTokensInfo(SdkBaseModel):
    id: str
    """Token identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesWithSymbol
    relationships: RelationshipsDataPoolTokensInfo


class DataPoolTokensInfoDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesWithSymbolDict
    relationships: RelationshipsDataPoolTokensInfoDict
