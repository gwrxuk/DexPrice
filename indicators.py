import pandas as pd
import numpy as np

def calculate_sma(series, period=120):
    return series.rolling(window=period).mean()

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    # Use exponential moving average for smoother RSI (wilder's method approximation)
    # Or standard SMA method. Let's use Wilder's Smoothing as is common.
    # Actually, standard pandas rolling mean is Simple RSI.
    # For Wilder's:
    delta = series.diff()
    up, down = delta.copy(), delta.copy()
    up[up < 0] = 0
    down[down > 0] = 0
    
    # Calculate the EWMA
    roll_up1 = up.ewm(span=period, adjust=False).mean()
    roll_down1 = down.abs().ewm(span=period, adjust=False).mean()
    
    # Calculate the RSI based on EWMA
    RS1 = roll_up1 / roll_down1
    RSI1 = 100.0 - (100.0 / (1.0 + RS1))
    return RSI1

def calculate_atr(df, period=14):
    high_low = df['high'] - df['low']
    high_close = np.abs(df['high'] - df['close'].shift())
    low_close = np.abs(df['low'] - df['close'].shift())
    
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = np.max(ranges, axis=1)
    
    return true_range.rolling(window=period).mean()

def calculate_recent_high_low(df, days=30, timeframe_hours=4):
    periods = int((days * 24) / timeframe_hours)
    recent_high = df['high'].rolling(window=periods).max()
    recent_low = df['low'].rolling(window=periods).min()
    return recent_high, recent_low

def add_indicators(df):
    df['MA120'] = calculate_sma(df['close'], 120)
    df['RSI'] = calculate_rsi(df['close'], 14)
    df['ATR'] = calculate_atr(df, 14)
    df['Recent_High_30d'], df['Recent_Low_30d'] = calculate_recent_high_low(df)
    return df

if __name__ == "__main__":
    # Test loading
    try:
        df = pd.read_csv("data/BTC_USDT_4h.csv")
        df = add_indicators(df)
        print(df.tail())
    except FileNotFoundError:
        print("Data file not found. Run get_data.py first.")

