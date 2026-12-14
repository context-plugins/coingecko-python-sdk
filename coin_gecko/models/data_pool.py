from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_pool import AttributesDataPool, AttributesDataPoolDict
from .relationships_with_network import RelationshipsWithNetwork, RelationshipsWithNetworkDict


class DataPool(SdkBaseModel):
    id: str
    """Pool identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataPool
    relationships: RelationshipsWithNetwork
    """Related resources"""


class DataPoolDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataPoolDict
    relationships: RelationshipsWithNetworkDict
