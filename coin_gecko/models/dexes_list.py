from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_dexes_list import DataDexesList, DataDexesListDict


class DexesList(SdkBaseModel):
    data: list[DataDexesList]


class DexesListDict(TypedDict):
    data: list[DataDexesListDict]
