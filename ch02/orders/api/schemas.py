from datetime import datetime
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class Size(StrEnum):
    small = "small"
    medium = "medium"
    big = "big"


class StatusEnum(StrEnum):
    created = "created"
    paid = "paid"
    progress = "progress"
    cancelled = "cancelled"
    dispatched = "dispatched"
    delivered = "delivered"


class OrderItemSchema(BaseModel):
    product: str
    size: Size
    quantity: Annotated[int, Field(ge=1, strict=True)] = 1

    # もし追加の検証が必要なら v2 では field_validator を使う
    # @field_validator("quantity")
    # @classmethod
    # def check_quantity(cls, v: int) -> int:
    #     # ここに独自ロジック
    #     return v


class CreateOrderSchema(BaseModel):
    # 注文の中の明細は1件以上必要
    order: list[OrderItemSchema] = Field(min_length=1)


class GetOrderSchema(CreateOrderSchema):
    id: UUID
    created: datetime
    status: StatusEnum


class GetOrdersSchema(BaseModel):
    orders: list[GetOrderSchema]