import pandas as pd
import matplotlib.pyplot as plt
import json
from get_data import fetch_data
from indicators import add_indicators
from ai_strategy import generate_grid_params, calibrate_params
from backtest_engine import GridBacktester
import os

def main():
    # 1. Get Data
    print("--- Step 1: Data Acquisition ---")
    data_file = "data/BTC_USDT_4h.csv"
    if not os.path.exists(data_file):
        df = fetch_data()
    else:
        df = pd.read_csv(data_file)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    if df is None or df.empty:
        print("No data available.")
        return

    # 2. Indicators
    print("\n--- Step 2: Calculating Indicators ---")
    df = add_indicators(df)
    
    # Get the latest market context (last completed candle)
    latest_row = df.iloc[-2] # -1 might be incomplete, use -2 or check timestamps. Binance API returns incomplete? No, usually completed.
    # Let's use last row.
    latest_row = df.iloc[-1]
    print(f"Latest Price: {latest_row['close']:.2f}")
    print(f"MA120: {latest_row['MA120']:.2f}")
    print(f"RSI: {latest_row['RSI']:.2f}")
    print(f"ATR: {latest_row['ATR']:.2f}")
    
    # 3. AI Strategy
    print("\n--- Step 3: AI Grid Parameter Generation ---")
    raw_params = generate_grid_params(latest_row)
    print("AI Suggested Params:", raw_params)
    
    # 4. Calibration
    print("\n--- Step 4: Python Calibration ---")
    calibrated_params = calibrate_params(raw_params, latest_row['ATR'], latest_row['close'])
    print("Calibrated Params:", calibrated_params)
    
    # Save Strategy to JSON
    output_dir = "results"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    with open(f'{output_dir}/strategy.json', 'w') as f:
        json.dump(calibrated_params, f, indent=4)
    print(f"Strategy saved to {output_dir}/strategy.json")
    
    # 5. Backtest / Scenario Reproduction
    print("\n--- Step 5: Scenario Reproduction (Sideways/Oscillation Verification) ---")
    
    # We want to test on a period that resembles the current "predicted" range or a known sideways period.
    # For demonstration, let's pick the last 30 days (approx 180 candles of 4h) to see how this grid would have performed.
    # OR find a period where RSI was between 40-60 consistently.
    
    # Let's simply backtest on the last 200 candles using the calibrated parameters.
    # This verifies if the current grid settings would have survived the recent market.
    
    backtest_data = df.tail(200).copy()
    bt = GridBacktester(backtest_data, calibrated_params)
    results = bt.run()
    
    print(f"Backtest Results (Last 200 periods):")
    print(f"Initial Balance: {results['initial_balance']:.2f}")
    print(f"Final Balance: {results['final_balance']:.2f}")
    print(f"Profit: {results['profit']:.2f} ({results['profit']/results['initial_balance']*100:.2f}%)")
    print(f"Trades Executed: {results['trades_count']}")
    
    # Visualization
    try:
        plt.figure(figsize=(12, 6))
        plt.plot(backtest_data['timestamp'], backtest_data['close'], label='Price')
        
        # Plot Grid Lines
        for g in bt.grids:
            plt.axhline(y=g, color='gray', linestyle='--', alpha=0.3)
            
        # Plot Buy/Sell points? Too many.
        
        plt.title('Grid Trading Backtest - Recent Scenario')
        plt.legend()
        plt.savefig(f'{output_dir}/backtest_result.png')
        print(f"Chart saved to {output_dir}/backtest_result.png")
    except Exception as e:
        print(f"Could not save chart: {e}")

if __name__ == "__main__":
    main()

