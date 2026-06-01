import argparse
import sys

from dotenv import load_dotenv

from .logging_config import setup_logging, get_logger
from .validators import validate_all_params, ValidationError
from .orders import place_order, print_order_summary, print_order_result, print_error_message


load_dotenv()


setup_logging()
logger = get_logger()


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot - Place orders via CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python -m bot.cli BTCUSDT BUY MARKET 1.0
  python -m bot.cli ETHUSDT SELL LIMIT 2.5 1800.00
  python -m bot.cli SOLUSDT SELL MARKET 10.0
""")
    
    parser.add_argument(
        "symbol",
        type=str,
        help="Trading pair symbol (e.g., BTCUSDT, ETHUSDT, SOLUSDT)"
    )
    
    parser.add_argument(
        "side",
        type=str,
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "order_type",
        type=str,
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "quantity",
        type=str,
        help="Order quantity (must be positive)"
    )
    
    parser.add_argument(
        "price",
        type=str,
        nargs="?",
        default=None,
        help="Limit price (required for LIMIT orders)"
    )
    
    return parser


def main(args=None) -> int:
    parser = create_parser()
    
    parsed_args = parser.parse_args(args)
    
    try:
        symbol, side, order_type, quantity, price = validate_all_params(
            symbol=parsed_args.symbol,
            side=parsed_args.side,
            order_type=parsed_args.order_type,
            quantity=parsed_args.quantity,
            price=parsed_args.price
        )
        
        print_order_summary(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        result = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        print_order_result(result)
        
        logger.info(
            f"Order completed: {side} {quantity} {symbol} - Status: {result['status']}"
        )
        
        return 0
        
    except ValidationError as e:
        print_error_message(str(e))
        logger.error(f"Validation error: {str(e)}")
        return 1
        
    except ValueError as e:
        print_error_message(
            f"Configuration Error: {str(e)}\n"
            "Please ensure API credentials are set in .env file."
        )
        logger.error(f"Configuration error: {str(e)}")
        return 1
        
    except Exception as e:
        print_error_message(
            f"Failed to place order: {str(e)}\n"
            "Check logs/trading.log for details."
        )
        logger.error(f"Order placement failed: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())