# Retail Order Simulator

A Kafka-based retail order simulator that demonstrates a complete order lifecycle from creation to delivery.

## Features

- **Order Producer**: Generates realistic retail orders with various products
- **Order Consumer**: Processes and tracks order events in real-time
- **Product Catalog**: 50 unique products with realistic pricing and SKUs
- **Order Lifecycle**: CREATED → SHIPPED → DELIVERED event flow
- **Multi-threaded**: Concurrent order creation with multiple workers
- **Kafka Integration**: Full integration with Apache Kafka for event streaming

## Prerequisites

- Python 3.7+
- Docker and Docker Compose
- Kafka running (available via docker-compose.yaml)

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start Kafka

```bash
docker compose -f .venv/docker-compose.yaml up -d
```

Verify Kafka is running:
```bash
docker ps --filter "name=kafka"
```

## Usage

### Run Producer (Order Creation)

```bash
python producer.py --workers 4
```

**Test mode** (limited orders):
```bash
python producer.py --test --workers 2
```

**Options:**
- `--test`: Run in test mode with 3 orders
- `--workers`: Number of concurrent order creators (default: 4)

### Run Consumer (Order Processing)

```bash
python consumer.py
```

This will listen to the `retail-orders` topic and display all incoming order events.

### Run Both Together

**Terminal 1 - Start Consumer:**
```bash
python consumer.py
```

**Terminal 2 - Start Producer:**
```bash
python producer.py
```

## Project Structure

- `producer.py`: Kafka order producer - creates and publishes orders
- `consumer.py`: Kafka order consumer - processes order events
- `config.py`: Configuration settings (Kafka broker, topics, delays)
- `models.py`: Data models for orders and products
- `utils.py`: Utility functions for event handling
- `main.py`: Unified entry point
- `requirements.txt`: Python dependencies
- `.venv/docker-compose.yaml`: Kafka container configuration

## Kafka Topics

- `retail-orders`: Order events (CREATED, SHIPPED, DELIVERED)

## Order Event Structure

```json
{
  "order_id": "uuid",
  "status": "CREATED|SHIPPED|DELIVERED",
  "product_id": 1,
  "product_name": "Ultra Headphones",
  "sku": "UH001",
  "quantity": 2,
  "price": 129.99,
  "timestamp": "2026-01-28T20:35:00.000000+00:00"
}
```

## Configuration

Edit `config.py` to adjust:
- Kafka broker address
- Topic names
- Order processing delays
- Number of workers
- Quantity ranges

## Example Output

**Producer:**
```
[2026-01-28T20:35:10.123456+00:00] OrderService-1 | CREATED  | order_id=abc-123 | Ultra Headphones x2
```

**Consumer:**
```
[2026-01-28T20:35:10.123456+00:00] [CREATED  ] order_id=abc-123 | Ultra Headphones x2
```

## Troubleshooting

### Kafka Connection Error
- Ensure Kafka is running: `docker ps | grep kafka`
- Check broker address in `config.py`
- Verify port 9092 is accessible

### No Messages in Consumer
- Ensure producer is running
- Check consumer group: `CONSUMER_GROUP` in `config.py`
- Use `--earliest` to read from beginning

### Topic Not Found
- Topics are created automatically
- Verify Kafka is healthy

## License

MIT
