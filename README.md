# AI-Driven Grid Trading System

This project implements an intelligent Grid Trading strategy generator and backtester. It leverages technical analysis (MA120, RSI, ATR) and AI (via OpenAI) to determine optimal grid parameters, calibrates them using market volatility data, and verifies the strategy through scenario-based backtesting.

## 🚀 Features

*   **Automated Data Fetching**: Retrieves historical OHLCV data from Binance (default: BTC/USDT 4h).
*   **Technical Analysis**: Calculates key indicators:
    *   **MA120**: Long-term trend identification.
    *   **RSI (14)**: Sentiment and overbought/oversold detection.
    *   **ATR (14)**: Market volatility measurement for dynamic grid spacing.
    *   **30-Day High/Low**: Support and resistance levels.
*   **AI-Powered Strategy**: Generates trading parameters (Range, Grid Count, Direction) based on market context.
*   **Algorithmic Calibration**: Automatically adjusts AI suggestions against hard constraints (e.g., minimum grid step vs. ATR) to ensure profitability.
*   **Backtesting Engine**: Simulates the generated strategy on recent market data to verify logic in oscillating/sideways scenarios.
*   **Dockerized**: Fully containerized for easy deployment and reproducible execution.

## 🛠 Installation & Setup

### Prerequisites

*   Python 3.10+
*   Docker & Docker Compose (optional, for containerized run)
*   OpenAI API Key (optional, defaults to mock logic if not provided)

### Option A: Local Execution

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd dex-price
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment (Optional)**:
    Export your OpenAI API Key if you want to use the real AI model.
    ```bash
    export OPENAI_API_KEY="sk-..."
    ```
    *Note: If no key is provided, the system uses a built-in mock logic for demonstration.*

4.  **Run the System**:
    ```bash
    python main.py
    ```

### Option B: Docker Execution (Recommended)

1.  **Configure Environment**:
    Create a `.env` file or rename `env.example`:
    ```bash
    cp env.example .env
    # Edit .env and add your OPENAI_API_KEY
    ```

2.  **Run with Docker Compose**:
    ```bash
    docker-compose up --build
    ```

## 📂 Project Structure

```
├── main.py              # Entry point: Orchestrates data, AI, calibration, and backtest.
├── get_data.py          # Data fetching module (Binance via ccxt).
├── indicators.py        # Technical indicator calculation (Pandas/NumPy).
├── ai_strategy.py       # AI interaction and parameter calibration logic.
├── backtest_engine.py   # Event-driven backtesting engine for grid strategies.
├── requirements.txt     # Python dependencies.
├── Dockerfile           # Docker image definition.
├── docker-compose.yml   # Docker service configuration.
├── data/                # Directory for storing fetched CSV data (ignored by git).
└── results/             # Directory for output artifacts (strategy.json, charts).
```

## 📊 Outputs

After running the system, check the `results/` directory (or root if running locally without Docker modifications) for:

1.  **`strategy.json`**:
    Contains the calibrated grid parameters.
    ```json
    {
        "grid_type": "neutral",
        "upper_price": 105333.33,
        "lower_price": 80600.0,
        "grid_count": 12,
        "analysis": "...",
        "calibration_note": "Parameters accepted as is."
    }
    ```

2.  **`backtest_result.png`**:
    A visualization of the price action and grid levels during the backtest period, helping to visually verify the strategy's performance.

## 🤖 How It Works

1.  **Market Analysis**: The system fetches the latest 4-hour candles and computes indicators.
2.  **Prompt Generation**: A prompt describing the current market state (Trend, Volatility, Range) is sent to the AI.
3.  **Strategy Proposal**: The AI suggests a grid range (Upper/Lower) and density (Grid Count).
4.  **Calibration**: Python logic validates these parameters. For example, if the grid step is smaller than 0.5 * ATR, it reduces the grid count to prevent over-trading on noise.
5.  **Verification**: The calibrated strategy is run against the last 200 candles. If the market was sideways/oscillating, the grid should show a profit from "buying low and selling high".

## ⚠️ Disclaimer

This software is for educational and research purposes only. Do not use it as financial advice. Cryptocurrency trading involves high risk.

