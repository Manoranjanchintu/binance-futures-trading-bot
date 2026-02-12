import os
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class BinanceClientWrapper:
    """
    Wrapper for python-binance Client to handle initialization
    and configuration for Futures Testnet.
    """
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env file.")

        self.client = Client(self.api_key, self.api_secret)
        
        # Configure for Futures Testnet
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        # Force the client to use the testnet URL for futures calls
        # Note: python-binance might need explicit URL setting depending on version, 
        # but setting FUTURES_URL is the standard way for this library.

    def get_client(self) -> Client:
        """Returns the configured Binance Client instance."""
        return self.client

    def get_usdt_balance(self) -> float:
        """
        Fetches the current USDT balance of the Futures account.
        """
        try:
            # futures_account_balance returns a list of assets
            balances = self.client.futures_account_balance()
            for asset in balances:
                if asset['asset'] == 'USDT':
                    return float(asset['balance'])
            return 0.0
        except Exception as e:
            print(f"Warning: Could not fetch balance. Error: {e}")
            return 0.0
