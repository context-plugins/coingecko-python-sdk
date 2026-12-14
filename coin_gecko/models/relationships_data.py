from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network import Network, NetworkDict


class RelationshipsData(SdkBaseModel):
    network: Optional[Network] = UNSET


class RelationshipsDataDict(TypedDict):
    network: NotRequired[NetworkDict]
