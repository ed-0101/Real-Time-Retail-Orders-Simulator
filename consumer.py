# Kafka Consumer for Retail Order Simulator
import json
from kafka import KafkaConsumer
from kafka.errors import KafkaError
from datetime import datetime
from db import init_database, insert_order, get_order_count

# Kafka configuration
KAFKA_BROKER = "localhost:9092"
ORDERS_TOPIC = "retail-orders"
CONSUMER_GROUP = "order-processors"


def init_kafka_consumer():
    """Initialize Kafka consumer."""
    try:
        consumer = KafkaConsumer(
            ORDERS_TOPIC,
            bootstrap_servers=[KAFKA_BROKER],
            group_id=CONSUMER_GROUP,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='earliest',
            enable_auto_commit=True
        )
        print(f"[Consumer] Connected to Kafka broker at {KAFKA_BROKER}")
        print(f"[Consumer] Listening on topic '{ORDERS_TOPIC}' with group '{CONSUMER_GROUP}'")
        return consumer
    except Exception as e:
        print(f"[Consumer ERROR] Failed to connect to Kafka: {e}")
        raise


def process_order(event):
    """Process an order event from Kafka and store in database."""
    order_id = event.get("order_id")
    status = event.get("status")
    product_name = event.get("product_name")
    quantity = event.get("quantity")
    timestamp = event.get("timestamp")
    
    # Insert into database
    if insert_order(event):
        print(f"[{timestamp}] [{status:9}] order_id={order_id} | {product_name} x{quantity} | ✅ STORED")
    else:
        print(f"[{timestamp}] [{status:9}] order_id={order_id} | {product_name} x{quantity} | ❌ FAILED")


def start_consuming():
    """Start consuming orders from Kafka and store in PostgreSQL."""
    # Initialize database tables
    print("[Consumer] Initializing database...")
    init_database()
    
    print("[Consumer] Starting consumer...")
    consumer = init_kafka_consumer()
    
    print("[Consumer] Ready to consume orders...")
    
    try:
        for message in consumer:
            event = message.value
            process_order(event)
    except KeyboardInterrupt:
        print("\n[Consumer] Shutting down...")
        # Print summary
        count = get_order_count()
        print(f"[Consumer] Total orders stored: {count}")
    finally:
        consumer.close()
        print("[Consumer] Connection closed")


if __name__ == "__main__":
    start_consuming()
