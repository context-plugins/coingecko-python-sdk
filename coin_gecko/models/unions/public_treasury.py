from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..company_treasury import CompanyTreasury, CompanyTreasuryDict
from ..government_treasury import GovernmentTreasury, GovernmentTreasuryDict

PublicTreasury: TypeAlias = Annotated[CompanyTreasury | GovernmentTreasury | Unknown, Field(union_mode="left_to_right")]

PublicTreasuryDict: TypeAlias = CompanyTreasuryDict | GovernmentTreasuryDict
