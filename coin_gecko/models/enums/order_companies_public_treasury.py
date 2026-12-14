from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderCompaniesPublicTreasury(str, Enum):
    TOTAL_HOLDINGS_USD_DESC = "total_holdings_usd_desc"
    TOTAL_HOLDINGS_USD_ASC = "total_holdings_usd_asc"

    __str__ = str.__str__


OrderCompaniesPublicTreasuryOrStr: TypeAlias = Annotated[
    OrderCompaniesPublicTreasury | str, open_enum_validator(OrderCompaniesPublicTreasury)
]
