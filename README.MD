# Monte Carlo Investment Simulator

A comprehensive Monte Carlo simulation tool for investment portfolio analysis, risk assessment, and financial planning. This tool simulates thousands of possible investment outcomes using Geometric Brownian Motion to help investors understand potential returns, risks, and probabilities of achieving financial goals.

## Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Command Line Options](#command-line-options)
- [Usage Examples](#usage-examples)
- [Understanding the Output](#understanding-the-output)
- [Key Metrics Explained](#key-metrics-explained)
- [Advanced Usage](#advanced-usage)
- [Exporting Data](#exporting-data)
- [Scripting and Automation](#scripting-and-automation)
- [Limitations](#limitations)

## Overview

The Monte Carlo Investment Simulator uses stochastic modeling to project portfolio values over time. By running thousands of simulations with random market movements, it provides:

- Probability distributions of final portfolio values
- Risk metrics including Value at Risk (VaR) and Conditional VaR (CVaR)
- Probability of reaching investment goals
- Risk-adjusted performance metrics (Sharpe Ratio)
- Confidence intervals for investment outcomes

The simulation uses Geometric Brownian Motion (GBM), the standard model for financial asset prices, with parameters for expected return and volatility.

## Installation

### Prerequisites

- Python 3.6 or higher
- Standard library modules only (no external dependencies required)

### Setup

1. Save the script as `monte_carlo_invest.py`
2. Make it executable (Unix/Linux/Mac):
```bash
chmod +x monte_carlo_invest.py
```

3. Run directly:
```bash
python monte_carlo_invest.py --help
```

## Quick Start

Basic simulation with default parameters:
```bash
python monte_carlo_invest.py --initial 10000 --years 10
```

This runs 10,000 simulations of a $10,000 investment over 10 years with 7% expected annual return and 15% volatility.

## Command Line Options

### Required Arguments

| Argument | Description |
|----------|-------------|
| `-i, --initial` | Initial investment amount (e.g., 10000) |
| `-y, --years` | Investment horizon in years (e.g., 10) |

### Optional Parameters

| Argument | Default | Description |
|----------|---------|-------------|
| `-s, --simulations` | 10000 | Number of Monte Carlo simulations to run |
| `-r, --return` | 0.07 | Expected annual return (e.g., 0.07 = 7%) |
| `-v, --volatility` | 0.15 | Annual volatility (e.g., 0.15 = 15%) |
| `-rf, --risk-free` | 0.02 | Risk-free rate for Sharpe ratio calculation |
| `-c, --contribution` | 0 | Monthly contribution amount |
| `-g, --goal` | None | Target investment goal for probability calculation |
| `--confidence` | 0.95 | Confidence level for VaR/CVaR calculation |

### Flags

| Flag | Description |
|------|-------------|
| `--seed` | Random seed for reproducible results |
| `-v, --verbose` | Display progress updates and detailed output |
| `-q, --quiet` | Minimal output (only mean value and goal probability) |
| `--export` | Export simulation results to JSON file |

## Usage Examples

### 1. Basic Portfolio Simulation

Simulate $10,000 over 10 years with default market assumptions:
```bash
python monte_carlo_invest.py --initial 10000 --years 10 --verbose
```

### 2. Retirement Planning with Monthly Contributions

Save $50,000 initially, add $500 monthly, over 20 years, targeting $500,000:
```bash
python monte_carlo_invest.py --initial 50000 --years 20 --contribution 500 --goal 500000 --verbose
```

### 3. Conservative Portfolio

Lower return and volatility for a conservative investment approach:
```bash
python monte_carlo_invest.py --initial 100000 --years 15 --return 0.05 --volatility 0.10 --verbose
```

### 4. Aggressive Portfolio

Higher return and volatility for growth-focused investors:
```bash
python monte_carlo_invest.py --initial 50000 --years 10 --return 0.10 --volatility 0.20 --verbose
```

### 5. Risk Assessment with Higher Confidence

Calculate 99% Value at Risk for a $100,000 portfolio over 5 years:
```bash
python monte_carlo_invest.py --initial 100000 --years 5 --confidence 0.99 --verbose
```

### 6. Reproducible Results

Use a fixed random seed for consistent simulation results:
```bash
python monte_carlo_invest.py --initial 10000 --years 10 --seed 42 --verbose
```

## Understanding the Output

### Portfolio Values Section

- **Mean**: Average final portfolio value across all simulations
- **Median**: Middle value (50th percentile) - more robust than mean for skewed distributions
- **Standard Deviation**: Measure of outcome variability
- **Min/Max**: Best and worst case scenarios from simulations

### Percentiles Section

- **5th Percentile**: Only 5% of outcomes are worse than this (conservative estimate)
- **25th Percentile**: Lower quartile
- **75th Percentile**: Upper quartile
- **95th Percentile**: Only 5% of outcomes are better than this (optimistic estimate)

### Returns Section

- **Total Return**: Percentage gain from initial investment to mean final value
- **Annualized Return**: Return per year, compounded
- **Sharpe Ratio**: Risk-adjusted return (higher is better). Ratio of excess return to volatility.

### Risk Metrics Section

- **Probability of Profit**: Likelihood of ending with more than initial investment
- **Value at Risk (VaR)**: Maximum expected loss at given confidence level
- **Conditional VaR (CVaR)**: Average loss in worst-case scenarios beyond VaR

### Goal Probability

If a goal is specified:
- Percentage of simulations that reached or exceeded the goal
- Qualitative assessment: Likely (>=80%), Possible (50-80%), Unlikely (<50%)

## Key Metrics Explained

### Value at Risk (VaR)

VaR at 95% confidence means: "We are 95% confident that losses will not exceed this amount." For example, a VaR of $5,000 means there's only a 5% chance of losing more than $5,000.

### Conditional VaR (CVaR)

Also known as Expected Shortfall, CVaR represents the average loss in the worst 5% of scenarios. It's more conservative than VaR and better captures tail risk.

### Sharpe Ratio

The Sharpe Ratio measures return per unit of risk. A ratio above 1.0 is generally considered good, above 2.0 is excellent. It's calculated as:
```
(Expected Return - Risk-Free Rate) / Volatility
```

## Advanced Usage

### Comparing Investment Strategies

Run multiple scenarios and compare outputs:

```bash
# Conservative strategy
python monte_carlo_invest.py -i 100000 -y 20 -r 0.05 -v 0.10 -g 300000 -q

# Moderate strategy
python monte_carlo_invest.py -i 100000 -y 20 -r 0.07 -v 0.15 -g 300000 -q

# Aggressive strategy
python monte_carlo_invest.py -i 100000 -y 20 -r 0.10 -v 0.20 -g 300000 -q
```

### Analyzing Different Time Horizons

```bash
# Short-term (5 years)
python monte_carlo_invest.py -i 50000 -y 5 -v

# Medium-term (10 years)
python monte_carlo_invest.py -i 50000 -y 10 -v

# Long-term (20 years)
python monte_carlo_invest.py -i 50000 -y 20 -v
```

### Custom Asset Class Assumptions

Common asset class assumptions:

| Asset Class | Expected Return | Volatility |
|-------------|-----------------|------------|
| Cash | 0.02 | 0.03 |
| Bonds | 0.04 | 0.07 |
| Balanced (60/40) | 0.06 | 0.10 |
| Stocks (S&P 500) | 0.09 | 0.16 |
| Small Cap Stocks | 0.11 | 0.22 |
| Emerging Markets | 0.12 | 0.25 |

Example - S&P 500 simulation:
```bash
python monte_carlo_invest.py -i 10000 -y 10 -r 0.09 -v 0.16 -v
```

## Exporting Data

Export simulation results to JSON for further analysis:

```bash
python monte_carlo_invest.py --initial 10000 --years 10 --export
```

This creates `simulation_results.json` containing:
- All simulation parameters
- Complete array of final portfolio values

You can then analyze the data with other tools or create custom visualizations.

## Scripting and Automation

### Quiet Mode for Scripts

Use `--quiet` flag for minimal output suitable for scripting:

```bash
# Outputs only the mean final value
python monte_carlo_invest.py -i 10000 -y 10 -q

# Outputs mean value and goal probability
python monte_carlo_invest.py -i 10000 -y 10 -g 20000 -q
```

### Batch Processing

Create a shell script to run multiple scenarios:

```bash
#!/bin/bash
# run_scenarios.sh

echo "Initial,Years,Mean Final,Goal Probability" > results.csv

for initial in 10000 25000 50000; do
  for years in 10 15 20; do
    result=$(python monte_carlo_invest.py -i $initial -y $years -g 100000 -q)
    echo "$initial,$years,$result" >> results.csv
  done
done
```

### Python Integration

Import the simulator in your own Python scripts:

```python
from monte_carlo_invest import InvestmentMonteCarlo

# Initialize simulator
sim = InvestmentMonteCarlo(
    initial_amount=50000,
    years=20,
    simulations=50000,
    expected_return=0.07,
    volatility=0.15,
    monthly_contribution=500
)

# Run simulation
sim.run_simulation()

# Get metrics
metrics = sim.calculate_metrics()

# Check goal probability
goal_prob = sim.goal_probability(200000)

print(f"Mean final value: ${metrics['mean_final_value']:,.2f}")
print(f"Goal probability: {goal_prob:.1f}%")
```

## Limitations

1. **Normal Distribution Assumption**: The model assumes returns are normally distributed, which may underestimate extreme events (fat tails).

2. **Constant Parameters**: Expected return and volatility are assumed constant over the investment horizon, which is rarely true in practice.

3. **Independent Returns**: The model assumes daily returns are independent, though some autocorrelation may exist.

4. **No Market Regime Changes**: The model doesn't account for bull/bear market cycles or changing economic conditions.

5. **No Transaction Costs**: Fees, taxes, and trading costs are not included.

6. **No Inflation Adjustment**: Results are in nominal dollars unless you adjust the expected return downward for inflation.

7. **Parameter Sensitivity**: Results are highly sensitive to input parameters (return and volatility assumptions).

## Best Practices

1. **Use Conservative Estimates**: Historical returns may not predict future performance. Consider using lower expected returns and higher volatility than historical averages.

2. **Run Multiple Scenarios**: Test different assumptions to understand the range of possible outcomes.

3. **Focus on Percentiles**: The 25th and 75th percentiles give a realistic range of outcomes. The mean can be skewed by extreme positive results.

4. **Increase Simulations**: For more stable results, use at least 10,000 simulations (default) and increase to 50,000-100,000 for production use.

5. **Regular Updates**: Re-run simulations as market conditions and your personal situation change.

## License

This software is provided for educational and informational purposes. It is not financial advice. Always consult with a qualified financial advisor before making investment decisions.

## Support

For issues, questions, or feature requests, please submit an issue or contact the development team.
