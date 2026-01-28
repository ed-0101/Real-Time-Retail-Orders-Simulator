# Data models for Retail Orders
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Optional


@dataclass
class Product:
    """Product model."""
    product_id: int
    name: str
    sku: str
    price: float


@dataclass
class OrderEvent:
    """Order event model for Kafka messages."""
    order_id: str
    status: str  # CREATED, SHIPPED, DELIVERED
    product_id: int
    product_name: str
    sku: str
    quantity: int
    price: float
    timestamp: str

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return asdict(self)


@dataclass
class Order:
    """Complete order model."""
    order_id: str
    product_id: int
    product_name: str
    sku: str
    quantity: int
    price: float
    status: str  # CREATED, SHIPPED, DELIVERED
    created_at: str
    shipped_at: Optional[str] = None
    delivered_at: Optional[str] = None

    def to_dict(self):
        """Convert to dictionary."""
        return asdict(self)
