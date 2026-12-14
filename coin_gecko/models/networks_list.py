from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_networks_list import DataNetworksList, DataNetworksListDict


class NetworksList(SdkBaseModel):
    data: list[DataNetworksList]


class NetworksListDict(TypedDict):
    data: list[DataNetworksListDict]
