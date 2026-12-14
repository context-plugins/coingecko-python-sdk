from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_pool_search import AttributesDataPoolSearch, AttributesDataPoolSearchDict
from .relationships_with_network import RelationshipsWithNetwork, RelationshipsWithNetworkDict


class DataPoolSearch(SdkBaseModel):
    id: str
    """Pool identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataPoolSearch
    relationships: RelationshipsWithNetwork
    """Related resources"""


class DataPoolSearchDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataPoolSearchDict
    relationships: RelationshipsWithNetworkDict
