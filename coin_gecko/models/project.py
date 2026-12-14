from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_project import ImageProject, ImageProjectDict


class Project(SdkBaseModel):
    """Project information"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Project type"""

    id: Optional[str] = UNSET
    """Project ID"""

    name: Optional[str] = UNSET
    """Project name"""

    image: Optional[ImageProject] = UNSET
    """Project image URLs"""


class ProjectDict(TypedDict):
    type_: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    image: NotRequired[ImageProjectDict]
