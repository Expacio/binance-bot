# Binance Futures Testnet Trading Bot

A production-ready Python trading bot for placing orders on the Binance Futures Testnet. Built as an internship assignment, this bot demonstrates professional Python development with proper error handling, logging, validation, and CLI interface.

## Features

- **Market Orders**: Execute immediate buy/sell market orders
- **Limit Orders**: Place buy/sell orders at specific prices
- **CLI Interface**: Simple command-line interface for order placement
- **Comprehensive Logging**: All API requests, responses, and errors logged to file
- **Input Validation**: Robust validation of all user inputs with clear error messages
- **Error Handling**: Graceful handling of network failures, invalid inputs, and API errors
- **Environment Variables**: Secure configuration using .env file

## Project Structure

```
binance_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── cli.py               # CLI interface entry point
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement and formatting
│   ├── validators.py        # Input validation logic
│   └── logging_config.py    # Logging setup
├── logs/
│   └── trading.log          # Log file (auto-created)
├── requirements.txt         # Python dependencies
├── .env                     # API credentials (create from .env.example)
├── .env.example             # Example environment variables
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd binance_bot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup API Credentials**

   a. Get Binance Testnet credentials:
   - Visit: https://testnet.binancefuture.com/
   - Create an account or login
   - Generate API keys in Account > API Management
   
   b. Create `.env` file:
   ```bash
   cp .env.example .env
   ```
   
   c. Edit `.env` and add your credentials:
   ```env
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

   **⚠️ IMPORTANT**: Never commit `.env` with real credentials to version control!

## Usage

### View Help
```bash
python -m bot.cli --help
```

### Place a Market Order - BUY

Buy 1.0 BTC at market price:
```bash
python -m bot.cli BTCUSDT BUY MARKET 1.0
```

### Place a Market Order - SELL

Sell 2.5 ETH at market price:
```bash
python -m bot.cli ETHUSDT SELL MARKET 2.5
```

### Place a Limit Order - BUY

Buy 10 SOL with a maximum price of 25.50 USDT:
```bash
python -m bot.cli SOLUSDT BUY LIMIT 10 25.50
```

### Place a Limit Order - SELL

Sell 5 ADA with a minimum price of 0.75 USDT:
```bash
python -m bot.cli ADAUSDT SELL LIMIT 5 0.75
```

## Command Syntax

```bash
python -m bot.cli SYMBOL SIDE ORDER_TYPE QUANTITY [PRICE]
```

### Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| `SYMBOL` | Trading pair | BTCUSDT, ETHUSDT, SOLUSDT |
| `SIDE` | BUY or SELL | BUY, SELL |
| `ORDER_TYPE` | MARKET or LIMIT | MARKET, LIMIT |
| `QUANTITY` | Order quantity | 1.0, 2.5, 10 |
| `PRICE` | Limit price (LIMIT only) | 1800.00, 25.50 |

## Validation Rules

The bot enforces strict validation:

- **Symbol**: Required, minimum 3 characters (e.g., BTCUSDT)
- **Side**: Required, must be BUY or SELL
- **Order Type**: Required, must be MARKET or LIMIT
- **Quantity**: Required, must be a positive number
- **Price**: Required for LIMIT orders, must be a positive number

## Output Example

### Successful Market Order

```
==================================================
ORDER REQUEST SUMMARY
==================================================
Symbol:       BTCUSDT
Side:         BUY
Type:         MARKET
Quantity:     1.0
==================================================

==================================================
ORDER EXECUTION RESULT
==================================================
Order ID:              12345678
Symbol:                BTCUSDT
Status:                FILLED
Side:                  BUY
Type:                  MARKET
Quantity Ordered:      1.0000
Average Price:         40000.5000

✓ ORDER SUCCESSFUL
==================================================
```

## Logging

All operations are logged to `logs/trading.log`:

- **API Requests**: Logged before sending to Binance
- **API Responses**: Logged with order details after execution
- **Errors**: Full exception details logged for debugging
- **Validation**: All validation failures logged

View logs:
```bash
tail -f logs/trading.log
```

## Error Handling

The bot handles multiple error scenarios:

### Invalid Input
```
==================================================
ERROR
==================================================
Invalid side: 'BuY'. Must be one of: BUY, SELL
==================================================
```

### Missing Price for LIMIT Order
```
==================================================
ERROR
==================================================
Price is required for LIMIT orders.
==================================================
```

### API Credential Missing
```
==================================================
ERROR
==================================================
Configuration Error: BINANCE_API_KEY and BINANCE_API_SECRET 
environment variables are required. See .env.example for setup instructions.
==================================================
```

### Network or API Failure
```
==================================================
ERROR
==================================================
Failed to place order: [Specific error details]
Check logs/trading.log for details.
==================================================
```

## Available Trading Pairs

The Binance Futures Testnet supports many trading pairs. Common ones include:

- **BTCUSDT** - Bitcoin
- **ETHUSDT** - Ethereum
- **BNBUSDT** - Binance Coin
- **ADAUSDT** - Cardano
- **SOLUSDT** - Solana
- **XRPUSDT** - XRP
- **DOGEUSDT** - Dogecoin
- **LTCUSDT** - Litecoin

## API Rate Limits

The Binance Futures API has rate limits:

- **Weight-based limits**: 1200 weight per minute for testnet
- **Order limit**: 10 orders per second
- **Connection limit**: 10 connections per minute

The bot respects these limits. If you hit them, wait a minute before retrying.

## Troubleshooting

### "BINANCE_API_KEY and BINANCE_API_SECRET environment variables are required"

**Solution**: 
1. Verify `.env` file exists in the project root
2. Check that credentials are properly set in `.env`
3. Restart terminal/IDE after creating `.env`

### "Invalid API key or secret"

**Solution**:
1. Generate new API keys on https://testnet.binancefuture.com/
2. Ensure you're using testnet credentials, not mainnet
3. Update `.env` with correct credentials

### Order placement takes too long or times out

**Solution**:
1. Check your internet connection
2. Review logs: `tail -f logs/trading.log`
3. Try a simpler order (smaller quantity)

### "Order rejected by Binance"

**Solution**:
1. Check order parameters (symbol, quantity, price)
2. Verify balance in testnet account
3. Check minimum quantity requirements for the pair
4. Review Binance error message in logs

## Code Architecture

### Module Overview

- **`cli.py`**: Command-line interface using argparse
- **`client.py`**: Binance API wrapper with error handling
- **`orders.py`**: Order placement logic and result formatting
- **`validators.py`**: Input validation with clear error messages
- **`logging_config.py`**: Centralized logging configuration

### Design Principles

1. **Separation of Concerns**: Each module has a single responsibility
2. **Reusability**: Functions are designed to be reusable
3. **Error Handling**: All exceptions are caught and logged
4. **Logging**: Comprehensive logging at all levels
5. **Testing**: Code is structured for easy testing

## Security Considerations

1. **Never commit `.env` with real credentials**
2. **Use testnet credentials only** (not mainnet)
3. **Rotate API keys regularly**
4. **Disable API key download from Binance** if possible
5. **Use read-only API keys for testing** until needed

## Development

### Adding New Features

To add new features like canceling orders or checking account balance:

1. Add method to `BinanceClient` class in `client.py`
2. Add wrapper function in `orders.py` if needed
3. Add CLI argument handler in `cli.py`
4. Add validation in `validators.py` if needed

### Example: Add Order Cancellation

```python
def cancel_order(symbol: str, order_id: int) -> Dict[str, Any]:
    """Cancel an existing order."""
    client = BinanceClient(testnet=True)
    return client.client.cancel_order(symbol=symbol, orderId=order_id)
```

## Common Issues and Solutions

| Issue | Solution |
|-------|----------|
| Order failed with "Insufficient balance" | Check testnet account balance at https://testnet.binancefuture.com/ |
| "Invalid symbol" error | Verify symbol is correct (e.g., BTCUSDT not BTC) |
| Import errors | Ensure all dependencies installed: `pip install -r requirements.txt` |
| Permission denied on logs | Check file permissions or delete logs directory to let bot recreate it |

## Performance Notes

- **Market Orders**: Execute immediately at best available price
- **Limit Orders**: May not execute if price condition not met
- **Testnet**: May have slightly different performance than mainnet
- **Rate Limiting**: None enforced by default (but Binance API has limits)

## License

This project is provided as-is for educational and internship purposes.

## Support

For issues with the bot:
1. Check logs: `logs/trading.log`
2. Review validation error messages
3. Verify API credentials are correct
4. Ensure dependencies are installed: `pip list`

For Binance API issues:
- Visit: https://binance-docs.github.io/apidocs/futures/en/
- Check testnet at: https://testnet.binancefuture.com/

## Version

**Current Version**: 1.0.0

## Author

Built as an internship assignment - Production-ready Binance Futures Testnet Trading Bot
