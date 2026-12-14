from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeUsdAttributes(SdkBaseModel):
    """Volume in USD"""

    h24: Optional[str] = UNSET


class VolumeUsdAttributesDict(TypedDict):
    h24: NotRequired[str]
