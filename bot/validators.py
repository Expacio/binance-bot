from typing import Tuple


class ValidationError(Exception):
    pass


def validate_side(side: str) -> str:
    valid_sides = ["BUY", "SELL"]
    if side is None or side.strip() == "":
        raise ValidationError("Side is required. Must be BUY or SELL.")
    
    side_upper = side.upper()
    if side_upper not in valid_sides:
        raise ValidationError(
            f"Invalid side: '{side}'. Must be one of: {', '.join(valid_sides)}"
        )
    return side_upper


def validate_order_type(order_type: str) -> str:
    valid_types = ["MARKET", "LIMIT"]
    if order_type is None or order_type.strip() == "":
        raise ValidationError("Order type is required. Must be MARKET or LIMIT.")
    
    order_type_upper = order_type.upper()
    if order_type_upper not in valid_types:
        raise ValidationError(
            f"Invalid order type: '{order_type}'. Must be one of: {', '.join(valid_types)}"
        )
    return order_type_upper


def validate_symbol(symbol: str) -> str:
    if symbol is None or symbol.strip() == "":
        raise ValidationError("Symbol is required (e.g., BTCUSDT).")
    
    symbol_upper = symbol.upper()
    if len(symbol_upper) < 3:
        raise ValidationError(
            f"Invalid symbol: '{symbol}'. Symbol too short. Example: BTCUSDT"
        )
    return symbol_upper


def validate_quantity(quantity: str) -> float:
    if quantity is None or quantity.strip() == "":
        raise ValidationError("Quantity is required.")
    
    try:
        qty_float = float(quantity)
    except ValueError:
        raise ValidationError(
            f"Invalid quantity: '{quantity}'. Must be a valid number."
        )
    
    if qty_float <= 0:
        raise ValidationError(
            f"Invalid quantity: {qty_float}. Must be greater than 0."
        )
    return qty_float


def validate_price(price: str, order_type: str) -> float:
    if order_type == "MARKET":
        if price is not None:
            pass
        return None
    
    if price is None or price.strip() == "":
        raise ValidationError(
            "Price is required for LIMIT orders."
        )
    
    try:
        price_float = float(price)
    except ValueError:
        raise ValidationError(
            f"Invalid price: '{price}'. Must be a valid number."
        )
    
    if price_float <= 0:
        raise ValidationError(
            f"Invalid price: {price_float}. Must be greater than 0."
        )
    return price_float


def validate_all_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None
) -> Tuple[str, str, str, float, float]:
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price(price, validated_order_type)
    
    return (
        validated_symbol,
        validated_side,
        validated_order_type,
        validated_quantity,
        validated_price
    )
