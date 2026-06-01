from typing import Dict, Any

from .client import BinanceClient
from .validators import ValidationError
from .logging_config import get_logger


logger = get_logger()


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
) -> Dict[str, Any]:
    try:
        client = BinanceClient(testnet=True)
        
        if order_type == "MARKET":
            response = client.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )
        else:
            response = client.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )
        
        result = format_order_response(response)
        return result
        
    except Exception as e:
        logger.error(f"Error placing order: {str(e)}")
        raise


def format_order_response(response: Dict[str, Any]) -> Dict[str, Any]:
    executed_qty = float(response.get("executedQty", 0))
    cumulative_quote_qty = float(response.get("cumQuoteAssetTransactedQty", 0))
    
    avg_price = None
    if executed_qty > 0 and cumulative_quote_qty > 0:
        avg_price = cumulative_quote_qty / executed_qty
    
    result = {
        "order_id": response.get("orderId"),
        "symbol": response.get("symbol"),
        "status": response.get("status"),
        "side": response.get("side"),
        "order_type": response.get("type"),
        "executed_quantity": executed_qty,
        "average_price": avg_price,
        "success": response.get("status") in ["NEW", "PARTIALLY_FILLED", "FILLED"],
        "create_time": response.get("time")
    }
    
    return result


def print_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
) -> None:
    print("\n" + "="*50)
    print("ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"Symbol:       {symbol}")
    print(f"Side:         {side}")
    print(f"Type:         {order_type}")
    print(f"Quantity:     {quantity}")
    if price:
        print(f"Price:        {price}")
    print("="*50 + "\n")


def print_order_result(result: Dict[str, Any]) -> None:
    print("\n" + "="*50)
    print("ORDER EXECUTION RESULT")
    print("="*50)
    print(f"Order ID:              {result['order_id']}")
    print(f"Symbol:                {result['symbol']}")
    print(f"Status:                {result['status']}")
    print(f"Side:                  {result['side']}")
    print(f"Type:                  {result['order_type']}")
    print(f"Quantity Ordered:      {result['executed_quantity']:.4f}")
    
    if result['average_price']:
        print(f"Average Price:         {result['average_price']:.4f}")
    
    if result['success']:
        print(f"\n✓ ORDER SUCCESSFUL")
    else:
        print(f"\n✗ ORDER FAILED")
    print("="*50 + "\n")


def print_error_message(error_msg: str) -> None:
    print("\n" + "="*50)
    print("ERROR")
    print("="*50)
    print(f"{error_msg}")
    print("="*50 + "\n")
