import argparse
import sys
import logging
from bot.client import BinanceClientWrapper
from bot.orders import place_order
from bot.logging_config import setup_logging

def main():
    # Setup logging
    setup_logging()
    logger = logging.getLogger("trading_bot")

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot CLI")
    
    parser.add_argument("--symbol", type=str, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"], help="Order side (BUY or SELL)")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"], help="Order type (MARKET, LIMIT, STOP_LIMIT)")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT and STOP_LIMIT)")
    parser.add_argument("--stop_price", type=float, help="Stop price (required for STOP_LIMIT)")

    args = parser.parse_args()

    try:
        # Initialize Client
        client_wrapper = BinanceClientWrapper()
        client = client_wrapper.get_client()
        
        # Check and display balance
        balance = client_wrapper.get_usdt_balance()
        print(f"\nCurrent USDT Balance: {balance:.2f}")

        logger.info(f"Starting order placement: {args.symbol} {args.side} {args.type} {args.quantity}")

        # Place Order
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )

        if response:
            print("\n----- Order Successful -----")
            print(f"Order ID: {response.get('orderId')}")
            print(f"Status: {response.get('status')}")
            print(f"Executed Qty: {response.get('executedQty')}")
            print(f"Avg Price: {response.get('avgPrice')}")
            print("----------------------------\n")
        else:
            print("\nOrder Failed. Check logs for details.")
            sys.exit(1)

    except ValueError as e:
        logger.error(f"Configuration Error: {e}")
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.exception("An unexpected error occurred")
        print(f"Unexpected Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
