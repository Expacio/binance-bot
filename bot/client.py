import os
from typing import Dict, Any

from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

from .logging_config import get_logger


logger = get_logger()


class BinanceClient:
    def __init__(self, testnet: bool = True):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            raise ValueError(
                "BINANCE_API_KEY and BINANCE_API_SECRET environment variables are required. "
                "See .env.example for setup instructions."
            )
        
        self.testnet = testnet
        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=testnet
        )
        
        logger.info(f"Binance Futures client initialized. Testnet: {testnet}")
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        try:
            logger.info(
                f"Placing MARKET order: {side} {quantity} {symbol} on testnet={self.testnet}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            
            logger.info(
                f"Market order placed successfully. Order ID: {order.get('orderId')}"
            )
            return order
            
        except BinanceAPIException as e:
            error_msg = f"Binance API Error ({e.status_code}): {e.message}"
            logger.error(error_msg)
            raise
        except BinanceOrderException as e:
            error_msg = f"Binance Order Error: {e}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing market order: {str(e)}"
            logger.error(error_msg)
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ) -> Dict[str, Any]:
        try:
            logger.info(
                f"Placing LIMIT order: {side} {quantity} {symbol} @ {price} on testnet={self.testnet}"
            )
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            
            logger.info(
                f"Limit order placed successfully. Order ID: {order.get('orderId')}"
            )
            return order
            
        except BinanceAPIException as e:
            error_msg = f"Binance API Error ({e.status_code}): {e.message}"
            logger.error(error_msg)
            raise
        except BinanceOrderException as e:
            error_msg = f"Binance Order Error: {e}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing limit order: {str(e)}"
            logger.error(error_msg)
            raise
    
    def get_account_info(self) -> Dict[str, Any]:
        try:
            logger.debug("Fetching account information")
            account = self.client.futures_account()
            logger.debug("Account information retrieved successfully")
            return account
        except BinanceAPIException as e:
            error_msg = f"Failed to fetch account info: {e.message}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error fetching account: {str(e)}"
            logger.error(error_msg)
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        try:
            logger.debug(f"Fetching order status for {symbol} order {order_id}")
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            return order
        except BinanceAPIException as e:
            error_msg = f"Failed to fetch order status: {e.message}"
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error fetching order: {str(e)}"
            logger.error(error_msg)
            raise
