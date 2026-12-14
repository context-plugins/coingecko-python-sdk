from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes_data_onchain_simple_price import AttributesDataOnchainSimplePrice, AttributesDataOnchainSimplePriceDict


class DataOnchainSimplePrice(SdkBaseModel):
    id: str
    """Request ID"""

    type_: str = Field(alias="type")
    """Response type"""

    attributes: AttributesDataOnchainSimplePrice


class DataOnchainSimplePriceDict(TypedDict):
    id: str
    type_: str
    attributes: AttributesDataOnchainSimplePriceDict
