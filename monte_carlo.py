#!/usr/bin/env python3
"""
Monte Carlo Investment Simulator

This script simulates investment portfolio returns using Monte Carlo methods:
- Stock price path simulation (Geometric Brownian Motion)
- Portfolio value projections
- Risk metrics (VaR, CVaR, Sharpe Ratio)
- Probability of achieving investment goals

Usage:
    python monte_carlo_invest.py --initial 10000 --years 10 --simulations 10000 --verbose
    python monte_carlo_invest.py -i 50000 -y 20 -s 5000 -v --goal 200000
"""

import argparse
import random
import math
import sys
import json
from datetime import datetime
from collections import defaultdict
import statistics


class InvestmentMonteCarlo:
    """Monte Carlo simulator for investment portfolios."""
    
    def __init__(self, initial_amount, years, simulations=10000, 
                 expected_return=0.07, volatility=0.15, risk_free_rate=0.02,
                 monthly_contribution=0, seed=None, verbose=False):
        """
        Initialize the investment simulator.
        
        Args:
            initial_amount (float): Starting investment amount
            years (int): Investment horizon in years
            simulations (int): Number of Monte Carlo simulations
            expected_return (float): Expected annual return (e.g., 0.07 for 7%)
            volatility (float): Annual volatility (e.g., 0.15 for 15%)
            risk_free_rate (float): Risk-free rate for Sharpe ratio
            monthly_contribution (float): Monthly contribution amount
            seed (int): Random seed for reproducibility
            verbose (bool): Print progress updates
        """
        self.initial_amount = float(initial_amount)
        self.years = int(years)
        self.simulations = int(simulations)
        self.expected_return = float(expected_return)
        self.volatility = float(volatility)
        self.risk_free_rate = float(risk_free_rate)
        self.monthly_contribution = float(monthly_contribution)
        self.verbose = verbose
        
        # Set random seed if provided
        if seed is not None:
            random.seed(seed)
        
        # Storage for simulation results
        self.final_values = []
        self.paths = []
        
    def simulate_gbm(self, n_steps=252):
        """
        Simulate a single Geometric Brownian Motion path.
        
        Args:
            n_steps (int): Number of time steps per year (default: 252 trading days)
            
        Returns:
            list: Simulated prices/path
        """
        dt = 1.0 / n_steps
        path = [self.initial_amount]
        
        # GBM parameters
        drift = (self.expected_return - 0.5 * self.volatility ** 2) * dt
        diffusion = self.volatility * math.sqrt(dt)
        
        for _ in range(self.years * n_steps):
            # Generate random normal variable
            z = random.gauss(0, 1)
            
            # Add monthly contributions
            if self.monthly_contribution > 0 and len(path) % (n_steps // 12) == 0:
                path[-1] += self.monthly_contribution
            
            # GBM formula: S_t = S_{t-1} * exp((μ - σ²/2)dt + σ√dt * Z)
            new_value = path[-1] * math.exp(drift + diffusion * z)
            path.append(max(0, new_value))  # Prevent negative values
        
        return path
    
    def run_simulation(self):
        """Run all Monte Carlo simulations."""
        if self.verbose:
            print(f"📊 Starting Monte Carlo Investment Simulation")
            print(f"💰 Initial Investment: ${self.initial_amount:,.2f}")
            print(f"📅 Investment Horizon: {self.years} years")
            print(f"📈 Expected Return: {self.expected_return*100:.1f}%")
            print(f"📉 Volatility: {self.volatility*100:.1f}%")
            print(f"🔄 Simulations: {self.simulations:,}")
            if self.monthly_contribution > 0:
                print(f"💵 Monthly Contribution: ${self.monthly_contribution:,.2f}")
            print("-" * 50)
        
        # Progress tracking
        progress_step = max(1, self.simulations // 10)
        
        for sim in range(self.simulations):
            if self.verbose and sim % progress_step == 0:
                progress = (sim / self.simulations) * 100
                print(f"  Progress: {progress:.1f}%", end='\r')
            
            path = self.simulate_gbm()
            self.paths.append(path)
            self.final_values.append(path[-1])
        
        if self.verbose:
            print("\n✅ Simulation complete!")
    
    def calculate_metrics(self, confidence_level=0.95):
        """
        Calculate key investment metrics.
        
        Args:
            confidence_level (float): Confidence level for VaR/CVaR (default: 0.95)
            
        Returns:
            dict: Dictionary of calculated metrics
        """
        sorted_values = sorted(self.final_values)
        mean_value = statistics.mean(self.final_values)
        median_value = statistics.median(self.final_values)
        
        # Percentiles
        p5 = sorted_values[int(len(sorted_values) * 0.05)]
        p25 = sorted_values[int(len(sorted_values) * 0.25)]
        p75 = sorted_values[int(len(sorted_values) * 0.75)]
        p95 = sorted_values[int(len(sorted_values) * 0.95)]
        
        # Value at Risk (VaR) and Conditional VaR (CVaR)
        var_index = int(len(sorted_values) * (1 - confidence_level))
        var = mean_value - sorted_values[var_index]  # Loss relative to mean
        cvar = mean_value - statistics.mean(sorted_values[:var_index])
        
        # Returns
        total_return = (mean_value - self.initial_amount) / self.initial_amount * 100
        annualized_return = (mean_value / self.initial_amount) ** (1/self.years) - 1
        
        # Sharpe Ratio (assuming 252 trading days for annualization)
        daily_returns = []
        for path in self.paths:
            for i in range(1, len(path)):
                daily_returns.append((path[i] - path[i-1]) / path[i-1])
        
        avg_return = statistics.mean(daily_returns) * 252
        std_return = statistics.stdev(daily_returns) * math.sqrt(252)
        sharpe_ratio = (avg_return - self.risk_free_rate) / std_return if std_return > 0 else 0
        
        # Probability of profit
        profit_count = sum(1 for v in self.final_values if v > self.initial_amount)
        probability_profit = profit_count / self.simulations
        
        # Goal probability (if goal is set)
        goal_probability = None
        
        return {
            'mean_final_value': mean_value,
            'median_final_value': median_value,
            'std_dev': statistics.stdev(self.final_values),
            'min_value': min(self.final_values),
            'max_value': max(self.final_values),
            'percentile_5': p5,
            'percentile_25': p25,
            'percentile_75': p75,
            'percentile_95': p95,
            'var_95': var,
            'cvar_95': cvar,
            'total_return_percent': total_return,
            'annualized_return': annualized_return * 100,
            'sharpe_ratio': sharpe_ratio,
            'probability_profit': probability_profit * 100,
            'value_at_risk': var,
            'conditional_var': cvar,
            'confidence_level': confidence_level
        }
    
    def goal_probability(self, goal_amount):
        """Calculate probability of reaching a specific goal."""
        success_count = sum(1 for v in self.final_values if v >= goal_amount)
        return (success_count / self.simulations) * 100
    
    def print_results(self, metrics, goal_amount=None):
        """Print formatted results."""
        print("\n" + "="*60)
        print("📈 INVESTMENT SIMULATION RESULTS")
        print("="*60)
        
        print("\n💰 FINAL PORTFOLIO VALUES:")
        print(f"  Mean: ${metrics['mean_final_value']:,.2f}")
        print(f"  Median: ${metrics['median_final_value']:,.2f}")
        print(f"  Standard Deviation: ${metrics['std_dev']:,.2f}")
        print(f"  Min: ${metrics['min_value']:,.2f}")
        print(f"  Max: ${metrics['max_value']:,.2f}")
        
        print("\n📊 PERCENTILES:")
        print(f"  5th Percentile: ${metrics['percentile_5']:,.2f}")
        print(f"  25th Percentile: ${metrics['percentile_25']:,.2f}")
        print(f"  75th Percentile: ${metrics['percentile_75']:,.2f}")
        print(f"  95th Percentile: ${metrics['percentile_95']:,.2f}")
        
        print("\n📈 RETURNS:")
        print(f"  Total Return: {metrics['total_return_percent']:.2f}%")
        print(f"  Annualized Return: {metrics['annualized_return']:.2f}%")
        print(f"  Sharpe Ratio: {metrics['sharpe_ratio']:.3f}")
        
        print("\n⚠️  RISK METRICS:")
        print(f"  Probability of Profit: {metrics['probability_profit']:.1f}%")
        print(f"  Value at Risk (95%): ${metrics['value_at_risk']:,.2f}")
        print(f"  Conditional VaR (95%): ${metrics['conditional_var']:,.2f}")
        
        if goal_amount:
            prob = self.goal_probability(goal_amount)
            print(f"\n🎯 GOAL PROBABILITY (${goal_amount:,.2f}): {prob:.1f}%")
            print(f"  {('✅ Likely' if prob >= 80 else '⚠️ Possible' if prob >= 50 else '❌ Unlikely')}")
        
        print("\n" + "="*60)
    
    def export_results(self, filename="simulation_results.json"):
        """Export results to JSON file."""
        data = {
            'parameters': {
                'initial_amount': self.initial_amount,
                'years': self.years,
                'simulations': self.simulations,
                'expected_return': self.expected_return,
                'volatility': self.volatility,
                'risk_free_rate': self.risk_free_rate,
                'monthly_contribution': self.monthly_contribution
            },
            'final_values': self.final_values
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"📁 Results exported to {filename}")


def main():
    """Main function with argument parsing."""
    parser = argparse.ArgumentParser(
        description="Monte Carlo Investment Portfolio Simulator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic simulation
  %(prog)s --initial 10000 --years 10 --simulations 10000
  
  # With monthly contributions and goal
  %(prog)s -i 50000 -y 20 -s 5000 -c 500 -g 200000 -v
  
  # Conservative portfolio (lower return, lower volatility)
  %(prog)s -i 100000 -y 15 -r 0.05 -v 0.10 -v
  
  # Aggressive portfolio (higher return, higher volatility)
  %(prog)s -i 50000 -y 10 -r 0.10 -v 0.20 -v --goal 150000
        """
    )
    
    # Required/Common arguments
    parser.add_argument(
        '-i', '--initial',
        type=float,
        required=True,
        help='Initial investment amount (required)'
    )
    
    parser.add_argument(
        '-y', '--years',
        type=int,
        required=True,
        help='Investment horizon in years (required)'
    )
    
    # Optional parameters
    parser.add_argument(
        '-s', '--simulations',
        type=int,
        default=10000,
        help='Number of Monte Carlo simulations (default: 10,000)'
    )
    
    parser.add_argument(
        '-r', '--return',
        type=float,
        default=0.07,
        dest='expected_return',
        help='Expected annual return (default: 0.07 or 7%%)'
    )
    
    parser.add_argument(
        '-v', '--volatility',
        type=float,
        default=0.15,
        help='Annual volatility (default: 0.15 or 15%%)'
    )
    
    parser.add_argument(
        '-rf', '--risk-free',
        type=float,
        default=0.02,
        help='Risk-free rate (default: 0.02 or 2%%)'
    )
    
    parser.add_argument(
        '-c', '--contribution',
        type=float,
        default=0,
        help='Monthly contribution amount (default: 0)'
    )
    
    parser.add_argument(
        '-g', '--goal',
        type=float,
        default=None,
        help='Investment goal amount for probability calculation'
    )
    
    # Flags
    parser.add_argument(
        '--seed',
        type=int,
        default=None,
        help='Random seed for reproducibility'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Print verbose output with progress updates'
    )
    
    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='Print only essential results'
    )
    
    parser.add_argument(
        '--export',
        action='store_true',
        help='Export simulation results to JSON file'
    )
    
    parser.add_argument(
        '--confidence',
        type=float,
        default=0.95,
        help='Confidence level for VaR/CVaR (default: 0.95)'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Validate arguments
    if args.initial <= 0:
        print("❌ Error: Initial investment must be positive.", file=sys.stderr)
        sys.exit(1)
    
    if args.years <= 0:
        print("❌ Error: Investment horizon must be positive.", file=sys.stderr)
        sys.exit(1)
    
    if args.simulations <= 0:
        print("❌ Error: Number of simulations must be positive.", file=sys.stderr)
        sys.exit(1)
    
    if args.volatility <= 0:
        print("❌ Error: Volatility must be positive.", file=sys.stderr)
        sys.exit(1)
    
    if not (0 < args.confidence < 1):
        print("❌ Error: Confidence level must be between 0 and 1.", file=sys.stderr)
        sys.exit(1)
    
    # Run simulation
    try:
        simulator = InvestmentMonteCarlo(
            initial_amount=args.initial,
            years=args.years,
            simulations=args.simulations,
            expected_return=args.expected_return,
            volatility=args.volatility,
            risk_free_rate=args.risk_free,
            monthly_contribution=args.contribution,
            seed=args.seed,
            verbose=args.verbose and not args.quiet
        )
        
        # Run the simulation
        simulator.run_simulation()
        
        # Calculate metrics
        metrics = simulator.calculate_metrics(confidence_level=args.confidence)
        
        # Print results
        if args.quiet:
            # Minimal output for scripting
            print(f"{metrics['mean_final_value']:.2f}")
            if args.goal:
                prob = simulator.goal_probability(args.goal)
                print(f"{prob:.1f}")
        else:
            simulator.print_results(metrics, goal_amount=args.goal)
        
        # Export if requested
        if args.export:
            simulator.export_results()
        
        return 0
        
    except KeyboardInterrupt:
        print("\n⚠️  Simulation interrupted by user", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    sys.exit(main())
