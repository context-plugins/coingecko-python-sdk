from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_networks_list import AttributesDataNetworksList, AttributesDataNetworksListDict


class DataNetworksList(SdkBaseModel):
    id: str
    """Network identifier"""

    type_: str = Field(alias="type")
    """Resource type"""

    attributes: AttributesDataNetworksList


class DataNetworksListDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataNetworksListDict
