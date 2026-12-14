from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

IsHoneypot: TypeAlias = Annotated[bool | str | Unknown, Field(union_mode="left_to_right")]
"""Whether the token is a honeypot (boolean or 'unknown')"""

IsHoneypotDict: TypeAlias = bool | str
