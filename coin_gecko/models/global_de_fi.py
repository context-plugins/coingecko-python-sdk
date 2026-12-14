from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_global_de_fi import DataGlobalDeFi, DataGlobalDeFiDict


class GlobalDeFi(SdkBaseModel):
    data: DataGlobalDeFi


class GlobalDeFiDict(TypedDict):
    data: DataGlobalDeFiDict
