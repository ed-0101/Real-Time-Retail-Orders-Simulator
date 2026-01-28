"""
Generate detailed architecture documentation PDF for Retail Order Simulator
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime

# Create PDF document
pdf_path = "Retail_Order_Simulator_Architecture_Guide.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter,
                        rightMargin=0.75*inch, leftMargin=0.75*inch,
                        topMargin=0.75*inch, bottomMargin=0.75*inch)

# Container for PDF elements
elements = []

# Define styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#1f4788'),
    spaceAfter=30,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#2e5c8a'),
    spaceAfter=12,
    fontName='Helvetica-Bold'
)

subheading_style = ParagraphStyle(
    'SubHeading',
    parent=styles['Heading3'],
    fontSize=11,
    textColor=colors.HexColor('#4a7ba7'),
    spaceAfter=10,
    fontName='Helvetica-Bold'
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['BodyText'],
    fontSize=9.5,
    alignment=TA_JUSTIFY,
    spaceAfter=10,
    leading=12
)

code_style = ParagraphStyle(
    'Code',
    parent=styles['BodyText'],
    fontSize=8,
    fontName='Courier',
    textColor=colors.HexColor('#333333'),
    spaceAfter=8,
    leftIndent=20,
    backColor=colors.HexColor('#f0f0f0')
)

# Title Page
elements.append(Spacer(1, 1*inch))
elements.append(Paragraph("RETAIL ORDER SIMULATOR", title_style))
elements.append(Paragraph("Architecture & Code Guide", styles['Heading2']))
elements.append(Spacer(1, 0.3*inch))
elements.append(Paragraph("Real-Time Order Processing with Apache Kafka & PostgreSQL", styles['Heading3']))
elements.append(Spacer(1, 0.5*inch))
elements.append(Paragraph(f"<b>Document Generated:</b> {datetime.now().strftime('%B %d, %Y')}", body_style))
elements.append(Spacer(1, 0.2*inch))
elements.append(PageBreak())

# Table of Contents
elements.append(Paragraph("TABLE OF CONTENTS", heading_style))
elements.append(Spacer(1, 0.2*inch))
toc_items = [
    "1. Project Overview & Architecture",
    "2. Technology Stack",
    "3. Execution Flow (Program Order)",
    "4. Detailed File-by-File Explanation",
    "5. Code Walkthrough with Line-by-Line Explanations",
    "6. Data Models & Structures",
    "7. Kafka Topics & Message Flow",
    "8. Database Schema & Operations",
    "9. How to Run the System",
    "10. Use Cases & Scenarios"
]
for item in toc_items:
    elements.append(Paragraph(item, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 1. Project Overview & Architecture
elements.append(Paragraph("1. PROJECT OVERVIEW & ARCHITECTURE", heading_style))
elements.append(Spacer(1, 0.15*inch))

overview_text = """
The Retail Order Simulator is a <b>real-time event-driven system</b> that simulates a complete retail order lifecycle. 
It demonstrates how modern systems handle high-volume, concurrent order processing using <b>Apache Kafka</b> for 
streaming and <b>PostgreSQL</b> for persistent storage. The system creates orders at a rate of <b>5+ orders per second</b> 
and asynchronously transitions them through lifecycle states: CREATED → SHIPPED → DELIVERED.
"""
elements.append(Paragraph(overview_text, body_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("Key Characteristics:", subheading_style))
characteristics = [
    "✓ <b>Ultra-Fast Producer:</b> Generates 5+ orders per second with 8 concurrent workers",
    "✓ <b>Asynchronous Transitions:</b> Orders transition through lifecycle states independently",
    "✓ <b>Real-Time Processing:</b> Consumer listens and processes events in real-time",
    "✓ <b>Persistent Storage:</b> All events stored in PostgreSQL database",
    "✓ <b>Scalable Architecture:</b> Uses Kafka for distributed message handling",
    "✓ <b>Realistic Simulation:</b> Includes 100+ products with random order selection"
]
for char in characteristics:
    elements.append(Paragraph(char, body_style))
elements.append(Spacer(1, 0.3*inch))

elements.append(Paragraph("Architecture Diagram:", subheading_style))
arch_text = """
<font face="Courier" size="8">
┌─────────────────────────────────────────────────────────────────────────┐
│                       RETAIL ORDER SIMULATOR ARCHITECTURE                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌──────────────────────┐          ┌──────────────────────┐             │
│  │  PRODUCER (main.py)  │          │  CONSUMER (main.py)  │             │
│  │  + producer.py       │          │  + consumer.py       │             │
│  ├──────────────────────┤          ├──────────────────────┤             │
│  │ 8 Concurrent Workers │          │ Kafka Consumer       │             │
│  │ - Creator threads    │          │ - Listen to topic    │             │
│  │ - Shipper thread     │          │ - Process events     │             │
│  │ - Delivery thread    │          │ - Validate data      │             │
│  └──────────┬───────────┘          └──────────┬───────────┘             │
│             │                                  │                         │
│             └──────────────────┬───────────────┘                         │
│                                │                                         │
│                        ┌───────▼────────┐                                │
│                        │  APACHE KAFKA  │                                │
│                        │  Topic: retail │                                │
│                        │  -orders       │                                │
│                        └───────┬────────┘                                │
│                                │                                         │
│                        ┌───────▼──────────┐                              │
│                        │   POSTGRESQL     │                              │
│                        │  orders table    │                              │
│                        │  - order_id      │                              │
│                        │  - status        │                              │
│                        │  - timestamp     │                              │
│                        │  - product data  │                              │
│                        └──────────────────┘                              │
└─────────────────────────────────────────────────────────────────────────┘
</font>
"""
elements.append(Paragraph(arch_text, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 2. Technology Stack
elements.append(Paragraph("2. TECHNOLOGY STACK", heading_style))
elements.append(Spacer(1, 0.15*inch))

stack_data = [
    ['Component', 'Technology', 'Purpose'],
    ['Message Broker', 'Apache Kafka 3.x', 'High-speed streaming, event distribution'],
    ['Database', 'PostgreSQL 13+', 'Persistent storage, ACID compliance'],
    ['Python Version', 'Python 3.7+', 'Application runtime'],
    ['Python Libraries', 'kafka-python 2.0.2', 'Kafka client for Python'],
    ['', 'psycopg2-binary 2.9.9', 'PostgreSQL database adapter'],
    ['', 'reportlab 4.0.8', 'PDF generation'],
    ['Containerization', 'Docker & Docker Compose', 'Service orchestration'],
    ['Threading', 'Python threading', 'Concurrent order processing'],
    ['Serialization', 'JSON', 'Message format for Kafka topics'],
]

stack_table = Table(stack_data, colWidths=[1.5*inch, 2*inch, 2.5*inch])
stack_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2e5c8a')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 9),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('FONTSIZE', (0, 1), (-1, -1), 8),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
]))
elements.append(stack_table)
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 3. Execution Flow
elements.append(Paragraph("3. EXECUTION FLOW (PROGRAM ORDER)", heading_style))
elements.append(Spacer(1, 0.15*inch))

elements.append(Paragraph("Step-by-Step Execution Sequence:", subheading_style))
elements.append(Spacer(1, 0.1*inch))

execution_steps = """
<b>STEP 1: System Initialization</b><br/>
→ Docker starts PostgreSQL and Kafka containers<br/>
→ config.py loads all configuration parameters<br/>
→ models.py defines data structures<br/>
<br/>

<b>STEP 2: Start Consumer (First Terminal)</b><br/>
→ main.py parses command-line arguments<br/>
→ consumer.py initializes:<br/>
&nbsp;&nbsp;• init_kafka_consumer() connects to Kafka broker<br/>
&nbsp;&nbsp;• init_database() creates PostgreSQL tables<br/>
→ Consumer enters listening mode on 'retail-orders' topic<br/>
→ Waits for producer to send messages<br/>
<br/>

<b>STEP 3: Start Producer (Second Terminal)</b><br/>
→ main.py parses command-line arguments (--workers, --test)<br/>
→ producer.py initializes:<br/>
&nbsp;&nbsp;• init_kafka_producer() connects to Kafka broker<br/>
&nbsp;&nbsp;• Generates 100 realistic products<br/>
→ start_staged_simulation() launches:<br/>
&nbsp;&nbsp;• 8 Creator threads (rapid order generation)<br/>
&nbsp;&nbsp;• 1 Shipping thread (CREATED → SHIPPED transitions)<br/>
&nbsp;&nbsp;• 1 Delivery thread (SHIPPED → DELIVERED transitions)<br/>
<br/>

<b>STEP 4: Order Creation Phase</b><br/>
→ Each Creator thread executes order_worker():<br/>
&nbsp;&nbsp;• Generates unique order_id (8-digit integer)<br/>
&nbsp;&nbsp;• Selects random product from 100 products<br/>
&nbsp;&nbsp;• Creates CREATED event with JSON payload<br/>
&nbsp;&nbsp;• Sends to Kafka topic via send_to_kafka()<br/>
&nbsp;&nbsp;• Stores order in orders_by_status['CREATED'] list<br/>
&nbsp;&nbsp;• Minimal 0.01s delay → Creates 5+ orders/second<br/>
<br/>

<b>STEP 5: Order Transition Phase</b><br/>
→ Shipping thread executes shipping_worker():<br/>
&nbsp;&nbsp;• Monitors orders_by_status['CREATED'] list<br/>
&nbsp;&nbsp;• Randomly picks a CREATED order<br/>
&nbsp;&nbsp;• Transitions to SHIPPED status<br/>
&nbsp;&nbsp;• Sends SHIPPED event to Kafka<br/>
&nbsp;&nbsp;• Moves order to orders_by_status['SHIPPED'] list<br/>
<br/>
→ Delivery thread executes delivery_worker():<br/>
&nbsp;&nbsp;• Monitors orders_by_status['SHIPPED'] list<br/>
&nbsp;&nbsp;• Randomly picks a SHIPPED order<br/>
&nbsp;&nbsp;• Transitions to DELIVERED status<br/>
&nbsp;&nbsp;• Sends DELIVERED event to Kafka<br/>
&nbsp;&nbsp;• Order complete<br/>
<br/>

<b>STEP 6: Consumer Processing Phase</b><br/>
→ Consumer receives events from Kafka continuously<br/>
→ process_order() function:<br/>
&nbsp;&nbsp;• Parses JSON message<br/>
&nbsp;&nbsp;• Validates order data<br/>
&nbsp;&nbsp;• Calls insert_order() to store in PostgreSQL<br/>
&nbsp;&nbsp;• Prints confirmation with timestamp<br/>
<br/>

<b>STEP 7: Database Storage</b><br/>
→ db.py handles persistence:<br/>
&nbsp;&nbsp;• get_connection() establishes PostgreSQL connection<br/>
&nbsp;&nbsp;• insert_order() uses UPSERT logic:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;• First occurrence: INSERT new record<br/>
&nbsp;&nbsp;&nbsp;&nbsp;• Status update: UPDATE existing order_id<br/>
&nbsp;&nbsp;• Creates indexes for fast lookups<br/>
<br/>

<b>STEP 8: Continuous Operation</b><br/>
→ System runs indefinitely (until Ctrl+C)<br/>
→ Orders continuously created, shipped, delivered<br/>
→ Consumer continuously stores events<br/>
→ Database grows with each event<br/>
"""
elements.append(Paragraph(execution_steps, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 4. Detailed File-by-File Explanation
elements.append(Paragraph("4. DETAILED FILE-BY-FILE EXPLANATION", heading_style))
elements.append(Spacer(1, 0.15*inch))

# config.py
elements.append(Paragraph("4.1 config.py - Configuration Management", subheading_style))
config_desc = """
<b>Purpose:</b> Centralized configuration file containing all constants and settings<br/>
<b>First in Execution:</b> Imported by all other modules<br/>
<br/>
<b>Key Configurations:</b><br/>
• KAFKA_BROKER = "localhost:9092" - Kafka server location<br/>
• KAFKA_ORDERS_TOPIC = "retail-orders" - Primary Kafka topic name<br/>
• NUM_WORKERS = 4 - Number of concurrent creator threads<br/>
• DB credentials - PostgreSQL connection parameters<br/>
<br/>
<b>Why it exists:</b> Allows changing settings without modifying code logic
"""
elements.append(Paragraph(config_desc, body_style))
elements.append(Spacer(1, 0.2*inch))

# models.py
elements.append(Paragraph("4.2 models.py - Data Models", subheading_style))
models_desc = """
<b>Purpose:</b> Defines data structures using Python dataclasses<br/>
<b>Execution Order:</b> Imported before data processing starts<br/>
<br/>
<b>Key Classes:</b><br/>
• <b>Product:</b> Represents a product with id, name, sku, price<br/>
• <b>OrderEvent:</b> Represents Kafka message with order details and status<br/>
• <b>Order:</b> Complete order record for database storage<br/>
<br/>
<b>Why it exists:</b> Type safety, serialization, and data validation
"""
elements.append(Paragraph(models_desc, body_style))
elements.append(Spacer(1, 0.2*inch))

# db.py
elements.append(Paragraph("4.3 db.py - Database Operations", subheading_style))
db_desc = """
<b>Purpose:</b> Handles all PostgreSQL database interactions<br/>
<b>Execution Order:</b> First called by consumer to initialize tables<br/>
<br/>
<b>Key Functions:</b><br/>
• <b>get_connection():</b> Establishes PostgreSQL connection using psycopg2<br/>
• <b>init_database():</b> Creates tables and indexes (idempotent - safe to run multiple times)<br/>
• <b>insert_order():</b> Uses UPSERT to insert or update order records<br/>
&nbsp;&nbsp;→ ON CONFLICT (order_id) DO UPDATE ensures same order_id is updated, not duplicated<br/>
<br/>
<b>Database Schema:</b><br/>
orders table: id, order_id, status, product_id, product_name, sku, quantity, price, timestamp<br/>
Indexes: idx_order_id, idx_status, idx_timestamp (for fast queries)<br/>
<br/>
<b>Why it exists:</b> Persistence layer, ACID compliance, data integrity
"""
elements.append(Paragraph(db_desc, body_style))
elements.append(Spacer(1, 0.2*inch))

# producer.py
elements.append(Paragraph("4.4 producer.py - Order Generation & Publishing", subheading_style))
producer_desc = """
<b>Purpose:</b> Core business logic - generates orders and publishes to Kafka<br/>
<b>Execution Order:</b> Started after consumer, runs continuously<br/>
<b>Critical Components:</b><br/>
<br/>
• <b>Product Catalog:</b> Generates 100 unique products at module load time<br/>
&nbsp;&nbsp;→ Combines adjectives + items for product names<br/>
&nbsp;&nbsp;→ Auto-generates SKUs from product names<br/>
&nbsp;&nbsp;→ Random pricing between $9.99 - $499.99<br/>
<br/>
• <b>order_id_counter:</b> Thread-safe 8-digit integer counter<br/>
&nbsp;&nbsp;→ get_next_order_id() returns incremented ID<br/>
&nbsp;&nbsp;→ Uses threading.Lock() for thread safety<br/>
<br/>
• <b>orders_by_status dict:</b> In-memory tracking of orders<br/>
&nbsp;&nbsp;→ orders_by_status['CREATED'] = list of created orders<br/>
&nbsp;&nbsp;→ orders_by_status['SHIPPED'] = list of shipped orders<br/>
&nbsp;&nbsp;→ Thread-safe with orders_lock<br/>
<br/>
• <b>order_worker(worker_id, producer, products, max_orders):</b><br/>
&nbsp;&nbsp;→ Executed by each Creator thread<br/>
&nbsp;&nbsp;→ Creates orders in tight loop (0.01s delay)<br/>
&nbsp;&nbsp;→ Creates 5+ orders per second with 8 workers<br/>
<br/>
• <b>shipping_worker(producer):</b><br/>
&nbsp;&nbsp;→ Monitors CREATED orders<br/>
&nbsp;&nbsp;→ Randomly transitions to SHIPPED<br/>
&nbsp;&nbsp;→ Updates database via Kafka event<br/>
<br/>
• <b>delivery_worker(producer):</b><br/>
&nbsp;&nbsp;→ Monitors SHIPPED orders<br/>
&nbsp;&nbsp;→ Randomly transitions to DELIVERED<br/>
&nbsp;&nbsp;→ Completes order lifecycle<br/>
<br/>
<b>Why it exists:</b> Simulates realistic order creation at scale
"""
elements.append(Paragraph(producer_desc, body_style))
elements.append(Spacer(1, 0.2*inch))

# consumer.py
elements.append(Paragraph("4.5 consumer.py - Event Consumption & Storage", subheading_style))
consumer_desc = """
<b>Purpose:</b> Listens to Kafka events and persists to database<br/>
<b>Execution Order:</b> Started first (before producer)<br/>
<br/>
• <b>init_kafka_consumer():</b><br/>
&nbsp;&nbsp;→ Connects to Kafka broker on localhost:9092<br/>
&nbsp;&nbsp;→ Subscribes to 'retail-orders' topic<br/>
&nbsp;&nbsp;→ Uses consumer group 'order-processors'<br/>
&nbsp;&nbsp;→ Auto-commits offsets for reliability<br/>
<br/>
• <b>process_order(event):</b><br/>
&nbsp;&nbsp;→ Receives JSON event from Kafka<br/>
&nbsp;&nbsp;→ Extracts: order_id, status, product_name, quantity, timestamp<br/>
&nbsp;&nbsp;→ Calls insert_order() to persist<br/>
&nbsp;&nbsp;→ Prints formatted output with status symbol<br/>
<br/>
• <b>start_consuming():</b><br/>
&nbsp;&nbsp;→ Initializes database tables<br/>
&nbsp;&nbsp;→ Enters infinite loop: for message in consumer<br/>
&nbsp;&nbsp;→ Processes each Kafka message immediately<br/>
&nbsp;&nbsp;→ Catches KeyboardInterrupt for graceful shutdown<br/>
&nbsp;&nbsp;→ Prints final order count summary<br/>
<br/>
<b>Why it exists:</b> Decouples production from consumption, enables scalability
"""
elements.append(Paragraph(consumer_desc, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 5. Code Walkthrough
elements.append(Paragraph("5. CODE WALKTHROUGH WITH LINE-BY-LINE EXPLANATIONS", heading_style))
elements.append(Spacer(1, 0.15*inch))

elements.append(Paragraph("5.1 Order Creation Sequence (producer.py order_worker function)", subheading_style))
walkthrough1 = """
<font face="Courier" size="8">
# Line 1: Function signature<br/>
def order_worker(worker_id, producer, products, max_orders=None):<br/>
    # worker_id = "Creator-1", "Creator-2", etc. for identification<br/>
    # producer = KafkaProducer instance for sending messages<br/>
    # products = list of 100 product dictionaries<br/>
    # max_orders = None for infinite, or number for test mode<br/>
<br/>
    # Line 2: Track how many orders this worker created<br/>
    orders_created = 0<br/>
<br/>
    # Line 3: Main loop - runs until max_orders reached or infinite<br/>
    while max_orders is None or orders_created < max_orders:<br/>
<br/>
        # Line 4: Get unique order ID (10000001, 10000002, etc)<br/>
        order_id = get_next_order_id()<br/>
<br/>
        # Line 5: Randomly select one of 100 products<br/>
        product = random.choice(products)<br/>
<br/>
        # Line 6: Random quantity between 1-5 items<br/>
        qty = random.randint(1, 5)<br/>
<br/>
        # Line 7: Build CREATED event with all product data<br/>
        created_event = make_order_event(order_id, "CREATED", product, qty)<br/>
<br/>
        # Line 8: Send event to Kafka broker<br/>
        if send_to_kafka(producer, created_event, order_id):<br/>
            # Line 9: Print confirmation (only if send successful)<br/>
            print(f"[timestamp] Creator-X | CREATED | order_id=... | product | price")<br/>
<br/>
            # Line 10: Store in memory for shipping phase<br/>
            with orders_lock:<br/>
                orders_by_status["CREATED"].append({...})<br/>
<br/>
        # Line 11: Increment counter<br/>
        orders_created += 1<br/>
<br/>
        # Line 12: Minimal delay - create orders FAST<br/>
        time.sleep(0.01)  # 10ms = allows ~100 orders/sec per thread<br/>
</font>
"""
elements.append(Paragraph(walkthrough1, body_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("5.2 Order Shipping Sequence (producer.py shipping_worker function)", subheading_style))
walkthrough2 = """
<font face="Courier" size="8">
def shipping_worker(producer):<br/>
    # Runs continuously in background thread<br/>
    while True:<br/>
        # Check if any CREATED orders waiting to be shipped<br/>
        with orders_lock:<br/>
            if orders_by_status["CREATED"]:<br/>
                # Pick random order from CREATED list<br/>
                order_data = random.choice(orders_by_status["CREATED"])<br/>
                # Remove from CREATED (no longer pending)<br/>
                orders_by_status["CREATED"].remove(order_data)<br/>
                # Add to SHIPPED (now in transit)<br/>
                orders_by_status["SHIPPED"].append(order_data)<br/>
<br/>
        # Create SHIPPED event and send to Kafka<br/>
        if orders_by_status["CREATED"]:<br/>
            shipped_event = make_order_event(order_id, "SHIPPED", product, qty)<br/>
            send_to_kafka(producer, shipped_event, order_id)<br/>
            print(f"[timestamp] [Shipper] | SHIPPED | order_id=... | ✈️ DISPATCHED")<br/>
<br/>
        # Check frequently but not too often (50ms = 20 checks/sec)<br/>
        time.sleep(0.05)<br/>
</font>
"""
elements.append(Paragraph(walkthrough2, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 6. Data Models
elements.append(Paragraph("6. DATA MODELS & STRUCTURES", heading_style))
elements.append(Spacer(1, 0.15*inch))

elements.append(Paragraph("6.1 Kafka Message Format (OrderEvent)", subheading_style))
kafka_format = """
Every event sent to Kafka follows this JSON structure:<br/>
<br/>
<font face="Courier" size="8">
{<br/>
  "order_id": "10000042",           # Unique 8-digit identifier<br/>
  "status": "CREATED",               # One of: CREATED, SHIPPED, DELIVERED<br/>
  "product_id": 15,                  # Reference to product catalog<br/>
  "product_name": "Ultra Headphones",# Human-readable product name<br/>
  "sku": "UH015",                    # Stock Keeping Unit<br/>
  "quantity": 3,                     # Number of units ordered<br/>
  "price": 249.99,                   # Unit price<br/>
  "timestamp": "2026-01-28T16:14:52.231021+00:00"  # ISO format timestamp<br/>
}<br/>
</font>
<br/>
<b>Key Points:</b><br/>
• Each order_id appears 3 times (CREATED, SHIPPED, DELIVERED)<br/>
• Same order_id allows database to track lifecycle<br/>
• Timestamp shows when event was generated<br/>
• JSON serialization enables language-agnostic processing
"""
elements.append(Paragraph(kafka_format, body_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("6.2 Database Schema", subheading_style))
db_schema = """
<font face="Courier" size="8">
CREATE TABLE orders (<br/>
  id SERIAL PRIMARY KEY,                    # Auto-increment surrogate key<br/>
  order_id VARCHAR(255) UNIQUE NOT NULL,   # Business key (10000001, etc)<br/>
  status VARCHAR(50) NOT NULL,             # CREATED, SHIPPED, or DELIVERED<br/>
  product_id INTEGER NOT NULL,             # Links to product catalog<br/>
  product_name VARCHAR(255) NOT NULL,      # Denormalized for reporting<br/>
  sku VARCHAR(50) NOT NULL,                # Stock keeping unit<br/>
  quantity INTEGER NOT NULL,               # Order quantity<br/>
  price DECIMAL(10, 2),                    # Unit price<br/>
  timestamp TIMESTAMP NOT NULL,            # Event timestamp<br/>
  created_at TIMESTAMP DEFAULT NOW()       # DB insertion time<br/>
);<br/>
<br/>
CREATE INDEX idx_order_id ON orders(order_id);   # Fast lookups by order<br/>
CREATE INDEX idx_status ON orders(status);       # Fast queries by status<br/>
CREATE INDEX idx_timestamp ON orders(timestamp); # Time-range queries<br/>
</font>
<br/>
<b>UPSERT Logic:</b> ON CONFLICT (order_id) DO UPDATE<br/>
• First CREATED event: INSERT new row<br/>
• Second SHIPPED event: UPDATE same row (status changes)<br/>
• Third DELIVERED event: UPDATE same row (status changes)<br/>
• Prevents duplicate orders, maintains single source of truth
"""
elements.append(Paragraph(db_schema, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 7. Kafka Topics & Message Flow
elements.append(Paragraph("7. KAFKA TOPICS & MESSAGE FLOW", heading_style))
elements.append(Spacer(1, 0.15*inch))

flow_text = """
<b>Topic: retail-orders</b><br/>
• Single topic carries all event types<br/>
• Partitioned by order_id (ensures order events go to same partition)<br/>
• Retention: Configurable (default: 7 days)<br/>
<br/>
<b>Message Flow Timeline (Example Order):</b><br/>
<br/>
T=0.00s | Producer: order_id=10000042 | status=CREATED<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Sent to Kafka topic<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Consumer reads immediately<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Inserted into database<br/>
<br/>
T=2.34s | Producer: order_id=10000042 | status=SHIPPED<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Same order_id, different status<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Consumer reads and UPSERTS (updates same row)<br/>
<br/>
T=5.67s | Producer: order_id=10000042 | status=DELIVERED<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Final status change<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Consumer completes order lifecycle<br/>
<br/>
<b>Key Design Decision:</b> Using same order_id for all events allows:<br/>
• Tracking order lifecycle in single database row<br/>
• Referential integrity<br/>
• Time-series analysis (created → shipped → delivered durations)<br/>
• Easy troubleshooting (find all events for order X)
"""
elements.append(Paragraph(flow_text, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 8. Database Operations
elements.append(Paragraph("8. DATABASE OPERATIONS IN DETAIL", heading_style))
elements.append(Spacer(1, 0.15*inch))

db_ops = """
<b>Connection Pooling:</b><br/>
Each insert_order() call:<br/>
1. Calls get_connection() → Opens new connection<br/>
2. Creates cursor (lightweight query executor)<br/>
3. Executes INSERT...ON CONFLICT statement<br/>
4. Commits transaction (writes to disk)<br/>
5. Closes cursor and connection<br/>
<br/>
Note: For production, use connection pooling library (psycopg2.pool)<br/>
to avoid connection exhaustion at high throughput<br/>
<br/>
<b>UPSERT Behavior:</b><br/>
INSERT INTO orders (order_id, ...) VALUES (...)<br/>
ON CONFLICT (order_id) DO UPDATE<br/>
SET status = EXCLUDED.status,<br/>
&nbsp;&nbsp;&nbsp;timestamp = EXCLUDED.timestamp;<br/>
<br/>
→ First time (order_id doesn't exist): INSERT succeeds<br/>
→ Second time (same order_id): INSERT fails, UPDATE executes<br/>
→ No duplicate rows, only status updates<br/>
<br/>
<b>Query Examples:</b><br/>
• Get all CREATED orders: SELECT * FROM orders WHERE status='CREATED'<br/>
• Count by status: SELECT status, COUNT(*) FROM orders GROUP BY status<br/>
• Orders in last hour: SELECT * FROM orders WHERE timestamp > NOW() - INTERVAL 1 hour<br/>
• Find order details: SELECT * FROM orders WHERE order_id='10000042'
"""
elements.append(Paragraph(db_ops, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 9. How to Run
elements.append(Paragraph("9. HOW TO RUN THE SYSTEM", heading_style))
elements.append(Spacer(1, 0.15*inch))

run_instructions = """
<b>Prerequisites:</b><br/>
✓ Python 3.7+<br/>
✓ Docker & Docker Compose<br/>
✓ pip (Python package manager)<br/>
<br/>
<b>Installation:</b><br/>
<font face="Courier" size="8">
# 1. Install dependencies<br/>
pip install -r requirements.txt<br/>
<br/>
# 2. Start Kafka & PostgreSQL containers<br/>
docker compose -f .venv/docker-compose.yaml up -d<br/>
<br/>
# 3. Verify containers running<br/>
docker ps --filter "name=kafka"<br/>
</font>
<br/>
<b>Running the System:</b><br/>
<font face="Courier" size="8">
# Terminal 1: Start Consumer (first!)<br/>
python main.py consumer<br/>
<br/>
# Terminal 2: Start Producer<br/>
python main.py producer --workers 8<br/>
<br/>
# Test mode (limited orders):<br/>
python main.py producer --test --workers 2<br/>
</font>
<br/>
<b>Stopping:</b><br/>
<font face="Courier" size="8">
# Press Ctrl+C in producer and consumer terminals<br/>
# Then stop containers:<br/>
docker compose -f .venv/docker-compose.yaml down<br/>
</font>
<br/>
<b>Expected Output:</b><br/>
<font face="Courier" size="8">
Consumer:<br/>
[2026-01-28T16:14:52.231021+00:00] [CREATED] order_id=10000001 | Ultra Headphones x2 | $249.99 | ✅ STORED<br/>
[2026-01-28T16:14:52.234015+00:00] [SHIPPED] order_id=10000001 | Ultra Headphones x2 | ✈️ DISPATCHED<br/>
[2026-01-28T16:14:52.240012+00:00] [DELIVERED] order_id=10000001 | Ultra Headphones x2 | 📦 DELIVERED<br/>
</font>
"""
elements.append(Paragraph(run_instructions, body_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# 10. Use Cases
elements.append(Paragraph("10. USE CASES & REAL-WORLD SCENARIOS", heading_style))
elements.append(Spacer(1, 0.15*inch))

use_cases = """
<b>E-Commerce Platform:</b><br/>
• Simulates real customer orders<br/>
• Tests order processing pipeline under load<br/>
• Validates database performance with high volume<br/>
• Ensures Kafka handles concurrent producers/consumers<br/>
<br/>
<b>Data Pipeline Testing:</b><br/>
• Validates ETL processes with live streaming data<br/>
• Tests analytics aggregations (orders by status, time-range queries)<br/>
• Stress tests consumer applications<br/>
• Demonstrates event sourcing pattern<br/>
<br/>
<b>System Architecture Learning:</b><br/>
• Understand message-driven architecture<br/>
• Learn Kafka topic partitioning and consumer groups<br/>
• Study database ACID properties with concurrent updates<br/>
• See thread-safe patterns (locks, atomic operations)<br/>
<br/>
<b>Performance Optimization:</b><br/>
• Measure throughput (orders per second)<br/>
• Monitor latency (creation to delivery time)<br/>
• Identify database bottlenecks<br/>
• Tune Kafka broker settings<br/>
<br/>
<b>Scaling Scenarios:</b><br/>
• Increase workers: python main.py producer --workers 16 (more throughput)<br/>
• Increase topics: Deploy separate Kafka topics for shipments/deliveries<br/>
• Add consumer groups: Multiple consumers process same topic independently<br/>
• Shard database: Partition orders table by order_id for horizontal scaling<br/>
<br/>
<b>Monitoring & Observability:</b><br/>
• Track order counts: SELECT COUNT(*) FROM orders<br/>
• Status distribution: SELECT status, COUNT(*) FROM orders GROUP BY status<br/>
• Throughput: Monitor orders/second in consumer output<br/>
• Kafka metrics: Check topic lag, partition distribution<br/>
• Database: Monitor connection count, query performance
"""
elements.append(Paragraph(use_cases, body_style))
elements.append(Spacer(1, 0.3*inch))

# Final page - Troubleshooting
elements.append(PageBreak())
elements.append(Paragraph("TROUBLESHOOTING GUIDE", heading_style))
elements.append(Spacer(1, 0.15*inch))

troubleshooting = """
<b>Problem: "Failed to connect to Kafka broker"</b><br/>
→ Check: docker ps (verify kafka container running)<br/>
→ Fix: docker compose -f .venv/docker-compose.yaml up -d<br/>
<br/>
<b>Problem: "PostgreSQL connection refused"</b><br/>
→ Check: Is postgres_retail container running?<br/>
→ Fix: Verify credentials in db.py match docker-compose.yaml<br/>
<br/>
<b>Problem: "No orders appearing in database"</b><br/>
→ Check: Is consumer running BEFORE producer?<br/>
→ Check: Does consumer show "Connected to Kafka"?<br/>
→ Fix: Restart consumer, then start producer<br/>
<br/>
<b>Problem: "Producer too slow"</b><br/>
→ Check: Current worker count (default 4)<br/>
→ Fix: Use more workers: python main.py producer --workers 16<br/>
→ Check: Kafka broker resources (CPU, memory)<br/>
<br/>
<b>Problem: "High database latency"</b><br/>
→ Add more indexes: CREATE INDEX idx_product_id ON orders(product_id)<br/>
→ Use connection pooling (psycopg2.pool)<br/>
→ Archive old orders: DELETE FROM orders WHERE created_at < NOW() - INTERVAL 30 days<br/>
<br/>
<b>Problem: "Memory usage growing unbounded"</b><br/>
→ Check: orders_by_status dict growing infinitely?<br/>
→ Fix: Add cleanup: orders_by_status['DELIVERED'].clear() periodically<br/>
→ Monitor: Watch thread count and memory in process manager
"""
elements.append(Paragraph(troubleshooting, body_style))
elements.append(Spacer(1, 0.3*inch))

# Build PDF
doc.build(elements)
print(f"✅ Architecture documentation generated: {pdf_path}")
