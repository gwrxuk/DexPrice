import ccxt
import pandas as pd
import os
import datetime

def fetch_data(symbol='BTC/USDT', timeframe='4h', limit=1000):
    """
    Fetches OHLCV data from Binance using ccxt.
    """
    exchange = ccxt.binance()
    try:
        print(f"Fetching {symbol} {timeframe} data from Binance...")
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        
        df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        
        # Save to CSV
        filename = f"data/{symbol.replace('/', '_')}_{timeframe}.csv"
        df.to_csv(filename, index=False)
        print(f"Data saved to {filename}")
        return df
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

if __name__ == "__main__":
    fetch_data()

