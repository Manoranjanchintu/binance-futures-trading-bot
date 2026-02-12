import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .validators import validate_side, validate_order_type, validate_quantity, validate_price, validate_symbol, validate_stop_price

# Configure logger
logger = logging.getLogger("trading_bot")

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """
    Places an order on Binance Futures Testnet.
    
    Args:
        client: Configured Binance Client
        symbol: Trading symbol (e.g., BTCUSDT)
        side: BUY or SELL
        order_type: MARKET, LIMIT, or STOP_LIMIT
        quantity: Order quantity
        price: Order price (required for LIMIT and STOP_LIMIT)
        stop_price: Stop price (required for STOP_LIMIT)
        
    Returns:
        dict: Order response from Binance
    """
    try:
        # 1. Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        
        # Prepare params
        params = {
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
        }

        # 2. Logic based on order type
        if order_type == "MARKET":
            params["type"] = "MARKET"
            logger.info(f"Placing MARKET order: {params}")
            response = client.futures_create_order(**params)

        elif order_type == "LIMIT":
            price = validate_price(price, order_type)
            params["type"] = "LIMIT"
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancel
            logger.info(f"Placing LIMIT order: {params}")
            response = client.futures_create_order(**params)

        elif order_type == "STOP_LIMIT":
            price = validate_price(price, order_type)
            stop_price = validate_stop_price(stop_price, order_type)
            params["type"] = "STOP" # Binance API uses STOP or STOP_MARKET usually, but for STOP_LIMIT it is usually STOP with price and stopPrice
            # Check python-binance docs/behavior for STOP_LIMIT. 
            # Usually strict STOP_LIMIT requires `type='STOP'`, `price`, `stopPrice`.
            # Use 'STOP' type for Stop Limit in Futures.
            params["type"] = "STOP"
            params["price"] = price
            params["stopPrice"] = stop_price
            params["timeInForce"] = "GTC"
            logger.info(f"Placing STOP_LIMIT order: {params}")
            response = client.futures_create_order(**params)
            
        else:
             raise ValueError(f"Unsupported order type: {order_type}")

        if "algoId" in response:
            logger.info(f"Order Success (Algo): {response.get('algoId')}")
            # Normalize response for CLI output
            response['orderId'] = response['algoId']
            response['status'] = response['algoStatus'] # usually NEW
            response['executedQty'] = "0.00" # Algo orders don't execute immediately
            response['avgPrice'] = "0.00"
        else:
            logger.info(f"Order Success: {response.get('orderId')}")
            
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
        print(f"Error: Binance API Exception: {e.message}")
        return None
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception: {e.message}")
        print(f"Error: Network/Request Error: {e.message}")
        return None
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        print(f"Error: {str(e)}")
        return None
