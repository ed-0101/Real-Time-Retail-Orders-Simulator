# Main entry point for Retail Order Simulator
import argparse
import sys
from producer import start_staged_simulation, init_kafka_producer, products
from consumer import start_consuming
import config


def main():
    """Main entry point with argument handling."""
    parser = argparse.ArgumentParser(
        description="Retail Order Simulator - Kafka-based order processing system"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Producer command
    producer_parser = subparsers.add_parser("producer", help="Run order producer")
    producer_parser.add_argument(
        "--test", action="store_true",
        help="Run test mode with limited orders"
    )
    producer_parser.add_argument(
        "--workers", type=int, default=config.NUM_WORKERS,
        help=f"Number of concurrent workers (default: {config.NUM_WORKERS})"
    )
    
    # Consumer command
    consumer_parser = subparsers.add_parser("consumer", help="Run order consumer")
    
    args = parser.parse_args()
    
    if args.command == "producer":
        print("=" * 60)
        print("RETAIL ORDER PRODUCER")
        print("=" * 60)
        producer = init_kafka_producer()
        try:
            start_staged_simulation(
                producer, products,
                num_creators=args.workers,
                max_orders=3 if args.test else None
            )
        except KeyboardInterrupt:
            print("\n[Producer] Shutting down...")
        finally:
            producer.close()
            
    elif args.command == "consumer":
        print("=" * 60)
        print("RETAIL ORDER CONSUMER")
        print("=" * 60)
        start_consuming()
        
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
