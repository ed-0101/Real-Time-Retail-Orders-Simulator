# Database query utility - View stored orders
import argparse
from db import get_all_orders, get_orders_by_status, get_order_count


def display_orders(orders):
    """Display orders in a formatted table."""
    if not orders:
        print("[Query] No orders found.")
        return
    
    print("\n" + "="*120)
    print(f"{'ID':<5} {'Order ID':<40} {'Status':<10} {'Product':<30} {'SKU':<8} {'Qty':<5} {'Price':<10} {'Timestamp':<25}")
    print("="*120)
    
    for order in orders:
        order_id = order[0]
        uuid = order[1][:36]
        status = order[2]
        product_name = order[4][:28]
        sku = order[5]
        quantity = order[6]
        price = order[7]
        timestamp = str(order[8])[:19]
        
        print(f"{order_id:<5} {uuid:<40} {status:<10} {product_name:<30} {sku:<8} {quantity:<5} ${price:<9.2f} {timestamp:<25}")
    
    print("="*120 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Query retail orders from PostgreSQL database")
    
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # List all orders command
    list_parser = subparsers.add_parser("list", help="List all orders")
    list_parser.add_argument("--limit", type=int, default=None, help="Limit number of results")
    
    # Count command
    subparsers.add_parser("count", help="Get total count of orders")
    
    # Filter by status command
    status_parser = subparsers.add_parser("status", help="Filter orders by status")
    status_parser.add_argument("status", choices=["CREATED", "SHIPPED", "DELIVERED"], help="Order status")
    
    args = parser.parse_args()
    
    if args.command == "list":
        print(f"\n[Query] Fetching orders...")
        orders = get_all_orders(limit=args.limit)
        if orders:
            print(f"[Query] Found {len(orders)} order(s)")
        display_orders(orders)
        
    elif args.command == "count":
        count = get_order_count()
        print(f"\n[Query] Total orders in database: {count}\n")
        
    elif args.command == "status":
        print(f"\n[Query] Fetching orders with status: {args.status}")
        orders = get_orders_by_status(args.status)
        if orders:
            print(f"[Query] Found {len(orders)} order(s) with status {args.status}")
        display_orders(orders)
        
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
