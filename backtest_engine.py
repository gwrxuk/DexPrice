import pandas as pd
import numpy as np

class GridBacktester:
    def __init__(self, df, params):
        self.df = df
        self.params = params
        self.upper = params['upper_price']
        self.lower = params['lower_price']
        self.count = params['grid_count']
        self.grids = np.linspace(self.lower, self.upper, self.count + 1)
        self.grid_step = self.grids[1] - self.grids[0]
        
        # State
        self.positions = [] # List of prices where we hold a position
        self.cash = 10000 # Initial capital
        self.holdings = 0
        self.total_profit = 0
        self.trades = []
        
        # Initialize grid: Assume we buy 50% at start for neutral grid
        start_price = df.iloc[0]['close']
        
        # Simple Logic: 
        # For each grid line below current price, we should have a buy order filled (hold position)
        # For each grid line above, we have a sell order waiting.
        
        # Initial setup: Buy all grids below start price
        initial_buys = [g for g in self.grids if g < start_price]
        for price in initial_buys:
            cost = price # Simplification: assume we bought exactly at grid level
            # In reality we buy at current price, but for grid setup we assume we successfully accumulated
            # Let's adjust: we just buy initial amount at start price to cover the "grids below"
            quantity = (self.cash * 0.5) / len(initial_buys) / start_price # Allocate 50% capital
            # This is complex to simulate perfectly "mid-game". 
            # Let's use a simpler event-driven approach from scratch.
            
        self.reset()
        
    def reset(self):
        self.positions = [] 
        self.cash = 10000 
        self.holdings = 0
        self.total_profit = 0
        self.trades = []
        
        # Pre-fill open orders
        # Buy orders at every grid line below
        # Sell orders at every grid line above (if we had position)
        
        # To simplify: We start with 0 position. We place buy orders at all grids.
        # If a buy fills, we place a sell order one grid up.
        # If a sell fills, we place a buy order one grid down.
        
        # We need to track "active orders"
        self.buy_orders = {g: True for g in self.grids} # All grids are potential buy levels
        self.sell_orders = {} # Key: price, Value: Quantity
        
    def run(self):
        # Initial allocation logic for "Neutral" grid:
        # Usually implies holding some asset to sell as price goes up.
        # Let's assume we start with 0 and only buy as it drops, sell as it rises (Long Grid).
        # Or if "Neutral", we buy 50% immediately.
        
        start_price = self.df.iloc[0]['close']
        
        # Buying initial position for grids above start_price is not standard for pure grid, 
        # usually you buy base asset for the grids above current price so you can sell them.
        # Let's assume we implement a "Long Grid" logic starting from 0, or standard geometric.
        
        # Let's stick to a standard behavior:
        # 1. Place Buy limit orders at all grid levels BELOW current price.
        # 2. If we have inventory, Place Sell limit orders at grid levels ABOVE cost basis.
        
        # Correction: A neutral grid usually buys the range.
        # Let's simulate: Start with 50% USDT, 50% BTC.
        
        self.cash = 5000
        self.holdings = 5000 / start_price
        
        # Determine nearest grid level
        # We want to maintain: For every grid level L, if Price > L, we should hold 0 (sold). 
        # If Price < L, we should hold 1 unit (bought).
        # This is the core of grid trading: Holdings proportional to how many levels we are above.
        
        # Simplified simulation:
        # Unit size per grid
        unit_value = 100 # USDT per grid
        
        # We track state of each grid line.
        # Grid lines: g0, g1, ..., gN
        # If price crosses g_i from up to down -> Buy
        # If price crosses g_i from down to up -> Sell
        
        last_price = start_price
        
        history = []
        
        for index, row in self.df.iterrows():
            high = row['high']
            low = row['low']
            # We approximate intraday movement by checking crossings against High/Low
            
            # Check for Buy triggers (Price crossing grid down)
            # Find grids that are between Last Price and Low
            # (Last Price > Grid > Low)
            
            # Actually, robust way:
            # Check all grids.
            # If grid_price is within [low, high], we might trigger.
            # But direction matters.
            
            # Let's iterate grids.
            for grid_price in self.grids:
                # Buy Logic:
                # If we touched grid_price and we don't have a "position" for this grid level (or generic inventory)
                # But grid strategy is continuous.
                
                # Standard Loop:
                # 1. Check if we hit any SELL orders (High >= Sell Price)
                # 2. Check if we hit any BUY orders (Low <= Buy Price)
                
                # We need to manage orders dynamically.
                pass
            
            # Simplest Backtest Implementation:
            # We assume we rebalance at every grid line crossing.
            
            # 1. Identify crossed grid lines.
            # Range [min(last, low), max(last, high)] ? No, [low, high] covers the movement.
            # But exact path is unknown. We assume High/Low happened.
            # Pessimistic: Sell at High? Buy at Low? 
            # Usually: If Low < BuyOrder, Fill. If High > SellOrder, Fill.
            
            # Let's maintain a list of active Buy Orders and Sell Orders.
            # Initially:
            #  - Buy orders at all grids < current_price
            #  - Sell orders at all grids > current_price (assuming we have inventory for them)
             
            # Update orders based on current price if needed? No, grid is static.
            
            pass 
        
        # Let's write the real logic in the file loop
        return self.simulate(self.df)

    def simulate(self, df):
        # Standard Grid Strategy Simulation
        # 1. Setup: Calculate grid levels.
        # 2. Initial state: Price P0.
        #    For all levels L < P0: Place Buy Limit.
        #    For all levels L > P0: Place Sell Limit (assuming we bought them at P0? No, we need inventory).
        #    To make it simple "Neutral": We buy enough BTC to cover all Sell orders above P0.
        
        initial_price = df.iloc[0]['close']
        
        # Filter grids
        buy_levels = [g for g in self.grids if g < initial_price]
        sell_levels = [g for g in self.grids if g > initial_price]
        
        # Initial Capital
        initial_balance = 10000
        # Allocation:
        # We need 1 unit of BTC for every sell_level.
        # We need 1 unit of USDT for every buy_level.
        # Let's calculate Unit Size based on capital.
        
        # Max needed:
        # USDT: sum(buy_levels) * size
        # BTC: len(sell_levels) * size
        # Total Value approx: size * (sum(buy_levels) + len(sell_levels) * initial_price)
        
        # Simplified: Fixed amount per grid, e.g., 10 USDT.
        amount_per_grid_usdt = initial_balance / self.count # Rough allocation
        
        # State
        usdt = initial_balance
        btc = 0
        
        # Execute Initial Buy for Sell Side
        # We need len(sell_levels) * (amount_per_grid_usdt / initial_price) BTC
        btc_needed = len(sell_levels) * (amount_per_grid_usdt / initial_price)
        cost = btc_needed * initial_price
        if cost > usdt:
            # Adjust size
            ratio = usdt / cost
            btc_needed *= ratio
            amount_per_grid_usdt *= ratio
            
        usdt -= (btc_needed * initial_price)
        btc += btc_needed
        
        # Track active orders
        # Buy orders: List of prices
        active_buys = buy_levels[:]
        # Sell orders: List of prices
        active_sells = sell_levels[:]
        
        trades = []
        equity_curve = []
        
        btc_per_grid = btc_needed / len(sell_levels) if sell_levels else 0
        # If no sell levels (price above all grids), we hold 0 BTC.
        # If btc_per_grid is 0, we calculate based on USDT for buys.
        if btc_per_grid == 0 and active_buys:
             btc_per_grid = (amount_per_grid_usdt / initial_price) 
        
        for i, row in df.iterrows():
            high = row['high']
            low = row['low']
            timestamp = row['timestamp']
            
            # Check Buys
            # If Low drops below a buy level, we buy.
            # Then that level becomes a sell level.
            filled_buys = [b for b in active_buys if low <= b]
            for price in filled_buys:
                # Execute Buy
                # Cost = price * btc_per_grid
                if usdt >= price * btc_per_grid:
                    usdt -= price * btc_per_grid
                    btc += btc_per_grid
                    active_buys.remove(price)
                    # Place Sell at next grid up? 
                    # Usually Sell is placed at price + grid_step
                    sell_price = price + self.grid_step
                    if sell_price <= self.upper:
                        active_sells.append(sell_price)
                        active_sells.sort()
                    trades.append({'time': timestamp, 'type': 'buy', 'price': price})
            
            # Check Sells
            # If High rises above a sell level, we sell.
            filled_sells = [s for s in active_sells if high >= s]
            for price in filled_sells:
                # Execute Sell
                if btc >= btc_per_grid:
                    usdt += price * btc_per_grid
                    btc -= btc_per_grid
                    active_sells.remove(price)
                    # Place Buy at next grid down
                    buy_price = price - self.grid_step
                    if buy_price >= self.lower:
                        active_buys.append(buy_price)
                        active_buys.sort()
                    trades.append({'time': timestamp, 'type': 'sell', 'price': price})
            
            # Calculate Equity
            equity = usdt + (btc * row['close'])
            equity_curve.append(equity)
            
        return {
            "initial_balance": initial_balance,
            "final_balance": equity_curve[-1] if equity_curve else initial_balance,
            "trades_count": len(trades),
            "profit": (equity_curve[-1] - initial_balance) if equity_curve else 0,
            "equity_curve": equity_curve
        }

if __name__ == "__main__":
    # Test
    pass

