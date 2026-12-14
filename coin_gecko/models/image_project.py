from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageProject(SdkBaseModel):
    """Project image URLs"""

    thumb: Optional[str] = UNSET
    small: Optional[str] = UNSET
    large: Optional[str] = UNSET


class ImageProjectDict(TypedDict):
    thumb: NotRequired[str]
    small: NotRequired[str]
    large: NotRequired[str]
