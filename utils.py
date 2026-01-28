# Utility functions for Retail Order Simulator
import json
from datetime import datetime, timezone


def format_timestamp():
    """Get current timestamp in ISO format."""
    return datetime.now(timezone.utc).isoformat()


def create_order_event(order_id, status, product, quantity):
    """Create an order event."""
    return {
        "order_id": order_id,
        "status": status,
        "product_id": product["product_id"],
        "product_name": product["name"],
        "sku": product["sku"],
        "quantity": quantity,
        "price": product.get("price"),
        "timestamp": format_timestamp()
    }


def json_serializer(obj):
    """Custom JSON serializer for datetime objects."""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")


def pretty_print_event(event):
    """Pretty print an order event."""
    return (
        f"[{event.get('timestamp')}] "
        f"Status: {event.get('status'):10} | "
        f"Order: {event.get('order_id')} | "
        f"Product: {event.get('product_name')} | "
        f"Qty: {event.get('quantity')} | "
        f"Price: ${event.get('price'):.2f}"
    )
