import random
import time
import argparse
import threading
import json
from datetime import datetime, timezone
from kafka import KafkaProducer
from kafka.errors import KafkaError
from collections import defaultdict

# Kafka configuration
KAFKA_BROKER = "localhost:9092"
ORDERS_TOPIC = "retail-orders"

# Order state tracking
orders_by_status = defaultdict(list)  # {status: [order_data]}
orders_lock = threading.Lock()

# Generate a larger, realistic product catalog programmatically
products = []
_adjectives = ["Ultra", "Pro", "Smart", "Eco", "Max", "Prime", "Lite", "Hyper", "Neo", "Fresh", "Premium", "Deluxe", "Elite", "Expert", "Advanced"]
_items = [
    "Headphones", "Kettle", "Fitness Band", "Phone Case", "Running Shoes", "Backpack",
    "Coffee Maker", "Blender", "Monitor", "Keyboard", "Mouse", "Tablet", "Smartwatch",
    "Camera", "Charger", "Water Bottle", "Yoga Mat", "Desk Lamp", "Sunglasses", "Jacket",
    "Sneakers", "Toaster", "Air Purifier", "Vacuum", "Drone", "Router", "Speaker",
    "Microphone", "Flash Drive", "External SSD", "Gaming Chair", "Wireless Charger",
    "Wireless Mouse", "USB Hub", "HDMI Cable", "Power Bank", "Phone Stand",
    "Laptop Stand", "Webcam", "Microphone Stand", "Screen Protector", "Phone Mount",
    "Cable Organizer", "Desk Organizer", "Notebook", "Pen Set", "Desk Calendar",
    "Monitor Stand", "Keyboard Tray", "Mouse Pad", "Desk Chair", "Desk Shelf",
    "Bluetooth Speaker", "Portable Charger", "Car Charger", "Wall Charger", "Fast Charger"
]

for idx in range(1, 101):
    adj = random.choice(_adjectives)
    item = random.choice(_items)
    name = f"{adj} {item}"
    sku_prefix = ''.join([p[0] for p in item.split()[:2]]).upper() or 'PR'
    sku = f"{sku_prefix}{idx:03d}"
    price = round(random.uniform(9.99, 499.99), 2)
    products.append({"product_id": idx, "name": name, "sku": sku, "price": price})

# Order ID counter (8-digit integer)
order_id_counter = 10000000
order_id_lock = threading.Lock()


def get_next_order_id():
    """Generate next 8-digit order ID."""
    global order_id_counter
    with order_id_lock:
        order_id_counter += 1
        return str(order_id_counter)


def init_kafka_producer():
    """Initialize Kafka producer with connection to broker."""
    try:
        producer = KafkaProducer(
            bootstrap_servers=[KAFKA_BROKER],
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            key_serializer=lambda k: k.encode('utf-8') if k else None,
            acks='all',
            retries=3
        )
        print(f"[Producer] Connected to Kafka broker at {KAFKA_BROKER}")
        return producer
    except Exception as e:
        print(f"[Producer ERROR] Failed to connect to Kafka: {e}")
        raise


def make_order_event(order_id, status, product, qty):
    return {
        "order_id": order_id,
        "status": status,
        "product_id": product["product_id"],
        "product_name": product["name"],
        "sku": product["sku"],
        "quantity": qty,
        "price": product.get("price"),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def send_to_kafka(producer, event, order_id):
    """Send order event to Kafka topic."""
    try:
        future = producer.send(ORDERS_TOPIC, key=order_id, value=event)
        record_metadata = future.get(timeout=10)
        return True
    except KafkaError as e:
        print(f"[Kafka ERROR] Failed to send message: {e}")
        return False


def order_worker(worker_id, producer, products, max_orders=None):
    """
    Rapidly create orders without waiting for lifecycle transitions.
    """
    global orders_by_status, orders_lock
    orders_created = 0
    
    while max_orders is None or orders_created < max_orders:
        order_id = get_next_order_id()
        product = random.choice(products)
        qty = random.randint(1, 5)
        
        # Create order event
        created_event = make_order_event(order_id, "CREATED", product, qty)
        
        if send_to_kafka(producer, created_event, order_id):
            print(f"[{created_event['timestamp']}] {worker_id} | CREATED   | order_id={order_id} | {created_event['product_name']} x{qty} | ${created_event['price']:.2f}")
            
            # Store order in CREATED status
            with orders_lock:
                orders_by_status["CREATED"].append({
                    "order_id": order_id,
                    "product": product,
                    "qty": qty
                })
        
        orders_created += 1
        
        # Very minimal delay - create as fast as possible
        time.sleep(0.01)


def shipping_worker(producer):
    """
    Randomly pick CREATED orders and mark them as SHIPPED.
    """
    global orders_by_status, orders_lock
    
    while True:
        with orders_lock:
            if orders_by_status["CREATED"]:
                # Pick random order from CREATED
                order_data = random.choice(orders_by_status["CREATED"])
                order_id = order_data["order_id"]
                product = order_data["product"]
                qty = order_data["qty"]
                
                # Remove from CREATED
                orders_by_status["CREATED"].remove(order_data)
                
                # Add to SHIPPED
                orders_by_status["SHIPPED"].append(order_data)
        
        if orders_by_status["CREATED"]:  # Only proceed if we took an order
            shipped_event = make_order_event(order_id, "SHIPPED", product, qty)
            if send_to_kafka(producer, shipped_event, order_id):
                print(f"[{shipped_event['timestamp']}] [Shipper] | SHIPPED   | order_id={order_id} | {shipped_event['product_name']} x{qty} | ✈️ DISPATCHED")
        
        time.sleep(0.05)  # Check frequently


def delivery_worker(producer):
    """
    Randomly pick SHIPPED orders and mark them as DELIVERED.
    """
    global orders_by_status, orders_lock
    
    while True:
        with orders_lock:
            if orders_by_status["SHIPPED"]:
                # Pick random order from SHIPPED
                order_data = random.choice(orders_by_status["SHIPPED"])
                order_id = order_data["order_id"]
                product = order_data["product"]
                qty = order_data["qty"]
                
                # Remove from SHIPPED
                orders_by_status["SHIPPED"].remove(order_data)
        
        if orders_by_status["SHIPPED"]:  # Only proceed if we took an order
            delivered_event = make_order_event(order_id, "DELIVERED", product, qty)
            if send_to_kafka(producer, delivered_event, order_id):
                print(f"[{delivered_event['timestamp']}] [Delivery] | DELIVERED | order_id={order_id} | {delivered_event['product_name']} x{qty} | 📦 DELIVERED")
        
        time.sleep(0.05)  # Check frequently


def start_staged_simulation(producer, products, num_creators=4, max_orders=None):
    """Start order creation, shipping, and delivery threads."""
    # Start creator threads that produce orders rapidly
    creators = []
    for i in range(1, num_creators + 1):
        role = f"Creator-{i}"
        t = threading.Thread(target=order_worker, args=(role, producer, products, max_orders), daemon=True)
        creators.append(t)
        t.start()

    # Start shipping worker thread
    shipping_thread = threading.Thread(target=shipping_worker, args=(producer,), daemon=True)
    shipping_thread.start()

    # Start delivery worker thread
    delivery_thread = threading.Thread(target=delivery_worker, args=(producer,), daemon=True)
    delivery_thread.start()

    # Wait for creators if finite, otherwise run indefinitely
    if max_orders is not None:
        while any(t.is_alive() for t in creators):
            time.sleep(0.1)
        # Flush any remaining messages
        time.sleep(5)  # Wait for shipping/delivery to catch up
        producer.flush()
        print("[Producer] All orders sent successfully")
    else:
        while True:
            time.sleep(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Retail order lifecycle producer (Kafka)")
    parser.add_argument("--test", action="store_true", help="Run a short test with limited orders")
    parser.add_argument("--workers", type=int, default=4, help="Number of concurrent creator workers")
    args = parser.parse_args()

    # Initialize Kafka producer
    producer = init_kafka_producer()

    try:
        if args.test:
            # for test, run with limited orders
            start_staged_simulation(producer, products, num_creators=args.workers, max_orders=2)
        else:
            # continuous order generation
            start_staged_simulation(producer, products, num_creators=args.workers)
    except KeyboardInterrupt:
        print("\n[Producer] Shutting down...")
    finally:
        producer.close()
        print("[Producer] Connection closed")
