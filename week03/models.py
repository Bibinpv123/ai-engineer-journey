# week03/models.py
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field


class Customer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    plan: str = "standard"            # standard or premium


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(unique=True)


class TicketBase(SQLModel):
    title: str
    priority: str = "normal"
    customer_id: int = Field(foreign_key="customer.id")
    product_id: int | None = Field(default=None, foreign_key="product.id")


class Ticket(TicketBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    status: str = Field(default="open", index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class TicketCreate(TicketBase):
    pass


class TicketUpdate(SQLModel):
    status: str | None = None
    priority: str | None = None


class CustomerCreate(SQLModel):
    name: str
    plan: str = "standard"


class ProductCreate(SQLModel):
    name: str
