# Database module for PostgreSQL operations
import psycopg2
from psycopg2 import sql
from datetime import datetime

# PostgreSQL configuration
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "retail_user"
DB_PASSWORD = "retail_password"
DB_NAME = "retail_orders_db"

# SQL queries
CREATE_ORDERS_TABLE_PG = """
CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    order_id VARCHAR(255) UNIQUE NOT NULL,
    status VARCHAR(50) NOT NULL,
    product_id INTEGER NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    sku VARCHAR(50) NOT NULL,
    quantity INTEGER NOT NULL,
    price DECIMAL(10, 2),
    timestamp TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_order_id ON orders(order_id);
CREATE INDEX IF NOT EXISTS idx_status ON orders(status);
CREATE INDEX IF NOT EXISTS idx_timestamp ON orders(timestamp);
"""

INSERT_ORDER_QUERY = """
INSERT INTO orders (order_id, status, product_id, product_name, sku, quantity, price, timestamp)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (order_id) DO UPDATE
SET status = EXCLUDED.status,
    timestamp = EXCLUDED.timestamp;
"""


def get_connection():
    """Get database connection."""
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return conn
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to connect to PostgreSQL: {e}")
        raise


def init_database():
    """Initialize database and create tables."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Execute CREATE TABLE statement
        cursor.execute(CREATE_ORDERS_TABLE_PG)
        conn.commit()
        
        cursor.close()
        conn.close()
        
        print("[Database] Tables initialized successfully")
        return True
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to initialize database: {e}")
        return False


def insert_order(order_event):
    """
    Insert an order event into the database.
    
    Args:
        order_event (dict): Order event with keys: order_id, status, product_id, product_name, sku, quantity, price, timestamp
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Parse timestamp
        timestamp_str = order_event.get("timestamp")
        if timestamp_str:
            timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        else:
            timestamp = datetime.now()
        
        # Insert order
        cursor.execute(INSERT_ORDER_QUERY, (
            order_event.get("order_id"),
            order_event.get("status"),
            order_event.get("product_id"),
            order_event.get("product_name"),
            order_event.get("sku"),
            order_event.get("quantity"),
            order_event.get("price"),
            timestamp
        ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return True
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to insert order: {e}")
        return False


def get_all_orders(limit=None):
    """
    Retrieve all orders from database.
    
    Args:
        limit (int): Maximum number of orders to retrieve
    
    Returns:
        list: List of orders
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        if limit:
            query = "SELECT * FROM orders ORDER BY created_at DESC LIMIT %s;"
            cursor.execute(query, (limit,))
        else:
            query = "SELECT * FROM orders ORDER BY created_at DESC;"
            cursor.execute(query)
        
        orders = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return orders
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to retrieve orders: {e}")
        return []


def get_orders_by_status(status):
    """
    Retrieve orders by status.
    
    Args:
        status (str): Order status (CREATED, SHIPPED, DELIVERED)
    
    Returns:
        list: List of orders with specified status
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM orders WHERE status = %s ORDER BY created_at DESC;"
        cursor.execute(query, (status,))
        
        orders = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return orders
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to retrieve orders by status: {e}")
        return []


def get_order_count():
    """Get total count of orders in database."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM orders;")
        count = cursor.fetchone()[0]
        
        cursor.close()
        conn.close()
        
        return count
    except psycopg2.Error as e:
        print(f"[Database ERROR] Failed to get order count: {e}")
        return 0
