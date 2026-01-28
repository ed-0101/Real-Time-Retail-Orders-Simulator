# Configuration for Retail Order Simulator

# Kafka Configuration
KAFKA_BROKER = "localhost:9092"
KAFKA_ORDERS_TOPIC = "retail-orders"
KAFKA_SHIPMENTS_TOPIC = "retail-shipments"
KAFKA_DELIVERIES_TOPIC = "retail-deliveries"

# Consumer Groups
ORDERS_CONSUMER_GROUP = "order-processors"
SHIPMENTS_CONSUMER_GROUP = "shipment-processors"
DELIVERIES_CONSUMER_GROUP = "delivery-processors"

# Producer Configuration
PRODUCER_RETRIES = 3
PRODUCER_ACKS = "all"

# Consumer Configuration
CONSUMER_AUTO_OFFSET_RESET = "earliest"
CONSUMER_ENABLE_AUTO_COMMIT = True

# Order Processing Delays (seconds)
ORDER_TO_SHIP_MIN = 30.0
ORDER_TO_SHIP_MAX = 120.0
SHIP_TO_DELIVERY_MIN = 120.0
SHIP_TO_DELIVERY_MAX = 360.0

# Simulation Settings
NUM_WORKERS = 4
ORDER_CREATION_DELAY_MIN = 0.5
ORDER_CREATION_DELAY_MAX = 2.0
MIN_QUANTITY = 1
MAX_QUANTITY = 5
