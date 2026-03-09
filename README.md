Quant Trading Backtester
Project overview
Quant Trading Backtester is a lightweight Python framework for developing, testing, and analyzing algorithmic trading strategies on historical equity data.
It focuses on clarity and extensibility: each stage of the pipeline—data loading, signal generation, portfolio simulation, performance evaluation, and visualization—is implemented in a separate, well-defined module.

The repository comes with a fully working example based on a moving average crossover strategy applied to AAPL daily data.

Strategy explanation
The included example strategy is a moving average crossover:

Inputs:
Daily closing prices
A short-term moving average (default: 20 days)
A long-term moving average (default: 50 days)
Trading rules:
Buy signal (go long) when short_ma > long_ma
Flat (no position) when short_ma <= long_ma
Position sizing:
The example backtester buys 100 shares when transitioning from flat to long, and sells those 100 shares when the signal switches back to flat.
This simple trend-following logic is easy to understand and serves as a template for implementing more advanced strategies.

Data source
Historical price data is downloaded using the yfinance library:

Provider: Yahoo Finance via yfinance
Data frequency: Daily OHLCV (Open, High, Low, Close, Volume)
Example dataset: AAPL from 2015-01-01 to 2024-01-01
Storage:
Data is saved as CSV in the data/ folder (e.g. AAPL_2015-01-01_to_2024-01-01.csv).
You can easily adapt the data loader to fetch different tickers, date ranges, or frequencies.

Backtesting methodology
The backtesting engine simulates a simple long-only equity strategy:

Initial capital: Default 10,000 units of cash.
Execution model:
Trade on the same day as the signal (no slippage or transaction costs in the base example).
When a buy signal appears:
Hold 100 shares (if previously flat).
When the signal turns off:
Sell all held shares (return to flat).
Portfolio accounting:
Holdings: Market value of the position (shares_held × Close price).
Cash: Initial capital minus cumulative trade costs.
Total portfolio value: cash + holdings.
Daily returns: Percentage change of total portfolio value, day-over-day.
The modular design makes it straightforward to extend the engine with transaction costs, short selling, different position sizing rules, and more realistic execution assumptions.

Performance metrics
The project includes standard performance metrics to evaluate strategy quality:

Sharpe Ratio:
Annualized using 252 trading days.
Assumes returns are daily and excess over a 0% risk-free rate.
Max Drawdown:
Measures the worst peak-to-trough decline in portfolio value.
Reported as a positive fraction (e.g. 0.25 = 25% drawdown).
Total Return:
Overall percentage gain/loss:
(\text{Total Return} = \frac{\text{final value}}{\text{initial value}} - 1).
These metrics are computed from the simulated portfolio equity curve produced by the backtester.

Example results
The default pipeline (AAPL, 2015–2024, 20/50-day moving averages) produces:

A time series of trades (buy/sell events) based on the crossover logic.
A portfolio equity curve showing the evolution of total portfolio value.
Performance metrics printed to the console:
Annualized Sharpe ratio
Max drawdown
Total return
Visualization:
A PNG plot saved in the results/ folder (e.g. trading_results.png) with:
Stock price and buy/sell markers
Portfolio value over time
These outputs give a clear, visual and quantitative summary of strategy performance.

Project structure
A typical layout of the repository:

main.py
Orchestrates the full backtesting pipeline (load data → generate signals → run backtest → compute metrics → plot results).

data/

data_loader.py: Utilities to download historical OHLCV data using yfinance and save CSVs.
*.csv: Historical price data files (e.g. AAPL_2015-01-01_to_2024-01-01.csv).
strategies/

moving_average_strategy.py: Implements generate_signals() for the moving average crossover strategy.
backtester/

backtest_engine.py: Implements run_backtest() to simulate portfolio holdings, cash, total value, and daily returns.
metrics/

performance_metrics.py: Functions for Sharpe ratio, max drawdown, and total return.
results/

plot_results.py: Visualization utilities to plot price, trade signals, and portfolio value.
Generated figures (e.g. trading_results.png).
requirements.txt
Python dependencies (e.g. pandas, numpy, matplotlib, yfinance, scipy).

How to run the project
1. Install dependencies
Create and activate a virtual environment (recommended), then install requirements:

pip install -r requirements.txt
2. Download historical data (optional if CSV already exists)
Use the data loader to fetch data via yfinance. For example, from the project root:

python -m data.data_loader
This will download AAPL daily data from 2015-01-01 to 2024-01-01 and save it to data/AAPL_2015-01-01_to_2024-01-01.csv.

3. Run the backtest pipeline
From the project root:

python main.py
This will:

Load stock data from the CSV in data/ (prefers the AAPL file if present).
Generate moving average trading signals.
Run the backtest simulation with an initial capital of 10,000.
Compute Sharpe ratio, max drawdown, and total return.
Print performance metrics to the console.
Generate and save a results plot in the results/ folder (e.g. results/trading_results.png).
You can then open the PNG to visually inspect price, trade timing, and portfolio equity over time.