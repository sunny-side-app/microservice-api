from datetime import datetime
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict  # ← Extraは不要（非推奨のため）

# 共通のベースモデル: モデルで追加のプロパティを許可しないように設定
class BaseSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")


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


class OrderItemSchema(BaseSchema):
    product: str
    size: Size
    quantity: Annotated[int, Field(ge=1, strict=True)] = 1

    # 追加バリデーションが必要になったら v2 では field_validator を使ってください
    # from pydantic import field_validator
    # @field_validator("quantity")
    # @classmethod
    # def check_quantity(cls, v: int) -> int:
    #     return v


class CreateOrderSchema(BaseSchema):
    # 注文の中の明細は1件以上必要（1件でもOK）
    order: list[OrderItemSchema] = Field(min_length=1)


class GetOrderSchema(CreateOrderSchema):
    id: UUID
    created: datetime
    status: StatusEnum


class GetOrdersSchema(BaseSchema):
    orders: list[GetOrderSchema]
