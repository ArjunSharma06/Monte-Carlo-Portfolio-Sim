# Monte Carlo Portfolio Simulator

I built this short demo to explore how Monte Carlo simulations can be used for portfolio forecasting. The idea is simple: use historical stock data to model potential future outcomes and visualize the range of possibilities for a portfolio's value over time.

## What It Does

This tool fetches historical stock price data from Yahoo Finance, calculates mean returns and covariance matrices, and then runs thousands of Monte Carlo simulations to project potential portfolio values over a specified time horizon. The output is a visualization showing the distribution of possible outcomes, which helps in understanding portfolio risk and potential returns.

## How It Works

The simulation process involves:

1. **Data Collection**: Historical closing prices are downloaded for specified stocks using the yfinance library
2. **Statistical Analysis**: Daily returns are calculated, along with mean returns and the covariance matrix
3. **Monte Carlo Simulation**: Random price paths are generated using the Cholesky decomposition method to account for correlations between assets
4. **Visualization**: All simulated portfolio value trajectories are plotted to show the range of potential outcomes

## Requirements

This project requires Python 3.7 or higher and the following packages:

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing and array operations
- **matplotlib**: Plotting and visualization
- **yfinance**: Yahoo Finance API for downloading stock data

### Installing Dependencies

Install all required packages using the provided `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Alternatively, you can install packages individually:
```bash
pip install pandas numpy matplotlib yfinance
```

## Usage

Run the simulation with:
```bash
python mc.py
```

### Configuration

You can customize the simulation by modifying these parameters in `mc.py`:

- `stocklist`: List of stock tickers to include in the portfolio (currently set to `['GOOG']`)
- `mc_sims`: Number of Monte Carlo simulations to run (default: 10,000)
- `T`: Forecast period in days (default: 20 days)
- `initialportfolio`: Starting portfolio value in dollars (default: $1,000)
- `startdate` and `enddate`: Historical data range (currently set to last 300 days)

## Example Output

The script generates a matplotlib plot showing all simulated portfolio value trajectories over the forecast period. Each line represents one possible future outcome based on historical volatility and correlations.

## Technical Details

The simulation uses the Cholesky decomposition method to generate correlated random returns that respect the historical covariance structure of the assets. Portfolio weights are currently assigned randomly but are normalized to sum to 1.

## Future Prospects

There are several directions this project could grow:

### Short-term Enhancements
- **User Input Interface**: Add command-line arguments or a simple GUI for easier parameter configuration
- **Portfolio Optimization**: Implement efficient frontier calculation and optimal weight selection based on risk tolerance
- **Statistical Metrics**: Calculate and display Value at Risk (VaR), Conditional VaR, Sharpe ratio, and other risk metrics
- **Export Functionality**: Save simulation results to CSV and generate PDF reports with summary statistics

### Medium-term Features
- **Multi-asset Class Support**: Extend beyond stocks to include bonds, commodities, and cryptocurrencies
- **Custom Distributions**: Allow for non-normal return distributions (e.g., t-distribution, empirical distributions)
- **Scenario Analysis**: Add ability to stress-test portfolios under specific market conditions
- **Backtesting Framework**: Validate simulation accuracy against historical out-of-sample data
- **Interactive Visualizations**: Replace static plots with interactive Plotly or Bokeh charts

### Long-term Vision
- **Web Application**: Build a Flask or Streamlit web interface for broader accessibility
- **Real-time Data Integration**: Connect to live market data feeds for up-to-date simulations
- **Machine Learning Integration**: Incorporate ML models for return prediction and regime detection
- **Portfolio Rebalancing Strategies**: Simulate dynamic rebalancing approaches and compare performance
- **Multi-period Optimization**: Extend to long-term retirement planning and goal-based investing scenarios
- **Risk Factor Models**: Implement Fama-French or other factor models for more sophisticated risk decomposition

## Limitations

This is a demonstration project and should not be used for actual investment decisions. The simulation assumes:
- Returns follow a multivariate normal distribution
- Historical patterns will continue into the future
- No transaction costs or taxes
- Continuous rebalancing is possible

Real-world investing involves additional complexities not captured in this simplified model.

## Contributing

Suggestions and improvements are welcome. Feel free to fork the repository and submit pull requests.
