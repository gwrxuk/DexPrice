import json
import os
from openai import OpenAI

# Mock AI response generator if no API key is present or for testing
def mock_ai_response(market_context):
    price = market_context['current_price']
    atr = market_context['atr']
    recent_high = market_context['recent_high']
    recent_low = market_context['recent_low']
    
    # Simple heuristic to mimic AI logic
    upper = recent_high
    lower = recent_low
    if price > recent_high * 0.95:
        upper = price * 1.1
    if price < recent_low * 1.05:
        lower = price * 0.9
        
    grid_count = int((upper - lower) / (atr * 1.5)) # Ensure step is related to ATR
    if grid_count < 5: grid_count = 5
    if grid_count > 100: grid_count = 100
    
    analysis = (
        f"Based on current price {price:.2f} and ATR {atr:.2f}, the market is in a range "
        f"of {lower:.2f} to {upper:.2f}. MA120 suggests {market_context['trend']} trend. "
        "RSI indicates " + ("overbought" if market_context['rsi'] > 70 else "oversold" if market_context['rsi'] < 30 else "neutral") + " conditions."
    )
    
    return json.dumps({
        "grid_type": "neutral",
        "upper_price": round(upper, 2),
        "lower_price": round(lower, 2),
        "grid_count": grid_count,
        "analysis": analysis
    })

def generate_grid_params(market_data_row):
    """
    Constructs prompt and gets parameters from AI (or mock).
    """
    row = market_data_row
    market_context = {
        "current_price": row['close'],
        "ma120": row['MA120'],
        "rsi": row['RSI'],
        "atr": row['ATR'],
        "recent_high": row['Recent_High_30d'],
        "recent_low": row['Recent_Low_30d'],
        "trend": "bullish" if row['close'] > row['MA120'] else "bearish"
    }
    
    prompt = f"""
    Analyze the following market data and suggest grid trading parameters.
    Current Price: {market_context['current_price']}
    MA120: {market_context['ma120']}
    RSI: {market_context['rsi']}
    ATR: {market_context['atr']}
    30-Day High: {market_context['recent_high']}
    30-Day Low: {market_context['recent_low']}
    
    Return a JSON object with:
    - grid_type: "neutral", "long", or "short"
    - upper_price: number
    - lower_price: number
    - grid_count: integer
    - analysis: string (explanation)
    """
    
    # In a real scenario, we would call OpenAI API here.
    # client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    # response = client.chat.completions.create(...)
    
    # For this system build, we use the mock logic to ensure functional flow without keys.
    print("Generated Prompt for AI:")
    print(prompt)
    
    response_json = mock_ai_response(market_context)
    return json.loads(response_json)

def calibrate_params(params, atr, current_price):
    """
    Calibrates the AI parameters using Python logic.
    """
    upper = params['upper_price']
    lower = params['lower_price']
    count = params['grid_count']
    
    # Check grid step size
    step = (upper - lower) / count
    min_step = atr * 0.5  # Arbitrary rule: step should be at least half ATR
    
    calibrated = False
    reasons = []
    
    if step < min_step:
        new_count = int((upper - lower) / min_step)
        params['grid_count'] = max(new_count, 5) # Minimum 5 grids
        reasons.append(f"Grid step {step:.2f} too small vs ATR {atr:.2f}. Reduced grid count to {params['grid_count']}.")
        calibrated = True
        
    if upper <= current_price * 1.01:
        params['upper_price'] = current_price * 1.05
        reasons.append("Upper price too close to current price. Expanded upper limit.")
        calibrated = True
        
    if lower >= current_price * 0.99:
        params['lower_price'] = current_price * 0.95
        reasons.append("Lower price too close to current price. Expanded lower limit.")
        calibrated = True
        
    if calibrated:
        params['calibration_note'] = "Parameters calibrated: " + "; ".join(reasons)
    else:
        params['calibration_note'] = "Parameters accepted as is."
        
    return params

