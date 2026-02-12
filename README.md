# Unified Trading Bot - Binance Futures Testnet

A professional Python CLI application for placing MARKET, LIMIT, and STOP_LIMIT orders on the Binance Futures Testnet (USDT-M).

## Features

- **Order Types**: MARKET, LIMIT, STOP_LIMIT
- **Side**: BUY, SELL
- **Balance Check**: Automatically displays available USDT balance before placing orders.
- **Validation**: Robust input validation for all parameters.
- **Logging**: Detailed logging to `logs/trading.log` and console.
- **Error Handling**: Graceful handling of API and network errors.
- **Environment API**: Secure API key management using `.env`.

## Setup Instructions

### 1. Prerequisites

- Python 3.10+
- A Binance Futures Testnet Account

### 2. Create Binance Testnet Account

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures/BTCUSDT).
2. Log in or create an account.
3. Scroll down to find your **API Key** and **Secret Key**.

### 3. Installation

1. Clone the repository or navigate to the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Configuration

1. Copy `.env.example` to `.env`:
   - On Windows: `copy .env.example .env`
   - On Mac/Linux: `cp .env.example .env`
2. Open `.env` and paste your API Key and Secret:
   ```ini
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_secret_key
   ```

## Usage

Run the bot using `python cli.py` with the required arguments.

### Arguments

| Argument | Description | Required | Options |
| :--- | :--- | :--- | :--- |
| `--symbol` | Trading Pair | Yes | e.g., BTCUSDT |
| `--side` | Order Side | Yes | BUY, SELL |
| `--type` | Order Type | Yes | MARKET, LIMIT, STOP_LIMIT |
| `--quantity` | Order Quantity | Yes | float > 0 |
| `--price` | Limit Price | Conditional | Required for LIMIT/STOP_LIMIT |
| `--stop_price` | Stop Trigger Price | Conditional | Required for STOP_LIMIT |

### Example Commands

**1. Place a MARKET BUY Order**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

**2. Place a LIMIT SELL Order**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 95000
```

**3. Place a STOP_LIMIT Order** (Bonus Feature)
*Note: For a SELL STOP request, stop_price must be below current market price.*
```bash
# Example if current price is 67,000
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 65900 --stop_price 66000
```

## Logs

Logs are stored in `logs/trading.log`. They contain detailed information about requests, responses, and errors.

## Assumptions

- The bot interacts ONLY with the Binance Futures Testnet (`https://testnet.binancefuture.com/fapi`).
- The user has valid Testnet API keys.
- Network connectivity is available.

## Future Improvements

- Add support for modifying open orders.
- Add support for real mainnet via a configuration flag.
- Add unit tests.
