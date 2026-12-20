from enum import Enum
from datetime import datetime, timezone
from typing import Optional
from sqlmodel import SQLModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class OrderStatus(str, Enum):
    PREPARING = "preparing"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"

# This is how show in the database table, the table name will be "order"
class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    delivery_address: str
    item: str
    status: OrderStatus = Field(default=OrderStatus.PREPARING)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now, sa_column_kwargs={"onupdate": utc_now})


# Request model for creating and updating orders
class OrderCreate(SQLModel):
    customer_name: str
    delivery_address: str
    item: str


# Request model for updating order status and delivery address
class OrderUpdate(SQLModel):
    status: Optional[OrderStatus] = None
    delivery_address: Optional[str] = None


# Response model for order details
class OrderResponse(SQLModel):
    id: int
    customer_name: str
    delivery_address: str
    item: str
    status: OrderStatus
    created_at: datetime
    updated_at: datetime


# Response model for order status change log
class StatusLog(SQLModel):
    oder_id: int
    old_status: str
    new_status: str
    changed_at: datetime 