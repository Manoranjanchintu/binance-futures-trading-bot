from typing import Optional

class ValidationError(Exception):
    pass

def validate_side(side: str) -> str:
    """Validates order side (BUY or SELL)."""
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    """Validates order type (MARKET, LIMIT, STOP_LIMIT)."""
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValidationError(f"Invalid order type: {order_type}. Must be MARKET, LIMIT, or STOP_LIMIT.")
    return order_type

def validate_quantity(quantity: float) -> float:
    """Validates that quantity is positive."""
    if quantity <= 0:
        raise ValidationError(f"Invalid quantity: {quantity}. Must be greater than 0.")
    return quantity

def validate_price(price: Optional[float], order_type: str) -> float:
    """Validates price for LIMIT and STOP_LIMIT orders."""
    if order_type in ["LIMIT", "STOP_LIMIT"]:
        if price is None:
            raise ValidationError(f"Price is required for {order_type} orders.")
        if price <= 0:
            raise ValidationError(f"Invalid price: {price}. Must be greater than 0.")
        return price
    return 0.0

def validate_stop_price(stop_price: Optional[float], order_type: str) -> float:
    """Validates stop price for STOP_LIMIT orders."""
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValidationError(f"Stop Price is required for {order_type} orders.")
        if stop_price <= 0:
            raise ValidationError(f"Invalid stop price: {stop_price}. Must be greater than 0.")
        return stop_price
    return 0.0

def validate_symbol(symbol: str) -> str:
    """Validates symbol format (must be uppercase)."""
    if not symbol.isupper():
        raise ValidationError(f"Invalid symbol: {symbol}. Must be uppercase (e.g., BTCUSDT).")
    return symbol
