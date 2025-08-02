"""
Example Usage of Python Indicators
Demonstrates how to use the converted Pine Script indicators
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Import indicators
from fibonacci_ema_ribbon import create_fibonacci_ema_ribbon
from invincible_zigzag import create_invincible_zigzag
from momentum_zigzag import create_momentum_zigzag
from negative_volume_index import create_negative_volume_index

def create_sample_data(n_days: int = 100) -> pd.DataFrame:
    """Create sample market data for testing"""
    np.random.seed(42)
    
    # Generate dates
    start_date = datetime(2024, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(n_days)]
    
    # Generate price data with trend and noise
    base_price = 100
    trend = np.linspace(0, 20, n_days)  # Upward trend
    noise = np.random.normal(0, 2, n_days)
    
    close_prices = base_price + trend + noise
    
    # Generate OHLC data
    data = []
    for i, close in enumerate(close_prices):
        # Add some volatility
        volatility = abs(np.random.normal(0, 1))
        
        open_price = close_prices[i-1] if i > 0 else close
        high = max(open_price, close) + volatility
        low = min(open_price, close) - volatility
        volume = np.random.randint(1000, 10000)
        
        data.append({
            'open': open_price,
            'high': high,
            'low': low,
            'close': close,
            'volume': volume
        })
    
    return pd.DataFrame(data, index=dates)

def demonstrate_fibonacci_ema_ribbon():
    """Demonstrate Fibonacci EMA Ribbon indicator"""
    print("=== Fibonacci EMA Ribbon Demo ===")
    
    # Create sample data
    data = create_sample_data(200)
    
    # Create indicator
    fib_ribbon = create_fibonacci_ema_ribbon()
    
    # Calculate
    results = fib_ribbon.calculate(data)
    print(f"Calculated {len(results)} EMA levels")
    
    # Get trend direction
    trend = fib_ribbon.get_trend_direction()
    bullish_periods = (trend == 1).sum()
    bearish_periods = (trend == -1).sum()
    neutral_periods = (trend == 0).sum()
    
    print(f"Trend Analysis:")
    print(f"  Bullish periods: {bullish_periods}")
    print(f"  Bearish periods: {bearish_periods}")
    print(f"  Neutral periods: {neutral_periods}")
    
    # Generate signals
    signals = fib_ribbon.generate_signals(data)
    buy_signals = (signals == 1).sum()
    sell_signals = (signals == -1).sum()
    
    print(f"Signals Generated:")
    print(f"  Buy signals: {buy_signals}")
    print(f"  Sell signals: {sell_signals}")
    
    # Plot
    fib_ribbon.plot(data)
    
    return results, signals

def demonstrate_invincible_zigzag():
    """Demonstrate Invincible ZigZag indicator"""
    print("\n=== Invincible ZigZag Demo ===")
    
    # Create sample data
    data = create_sample_data(100)
    
    # Create indicator
    zigzag = create_invincible_zigzag(decimal_places=2, show_labels=True)
    
    # Calculate
    results = zigzag.calculate(data)
    print(f"Calculated percentage changes for {len(data)} candles")
    
    # Get summary statistics
    stats = zigzag.get_summary_statistics()
    print(f"Summary Statistics:")
    print(f"  Mean change: {stats.get('mean_change', 0):.4f}%")
    print(f"  Max gain: {stats.get('largest_gain', 0):.4f}%")
    print(f"  Max loss: {stats.get('largest_loss', 0):.4f}%")
    print(f"  Volatility: {stats.get('volatility', 0):.4f}")
    
    # Get extreme moves
    extreme_moves = zigzag.get_extreme_moves(threshold_percentile=90)
    print(f"Extreme Moves (90th percentile):")
    print(f"  Extreme gains: {len(extreme_moves.get('extreme_gains', []))}")
    print(f"  Extreme losses: {len(extreme_moves.get('extreme_losses', []))}")
    
    # Plot
    zigzag.plot(data)
    
    return results

def demonstrate_momentum_zigzag():
    """Demonstrate Momentum ZigZag indicator"""
    print("\n=== Momentum ZigZag Demo ===")
    
    # Create sample data
    data = create_sample_data(150)
    
    # Create indicator
    momentum_zigzag = create_momentum_zigzag(deviation=5.0, depth=10)
    
    # Calculate
    results = momentum_zigzag.calculate(data)
    print(f"Calculated momentum zigzag patterns")
    
    # Get swing points
    swing_points = momentum_zigzag.get_swing_points()
    print(f"Swing Points:")
    print(f"  Highs: {len(swing_points.get('highs', []))}")
    print(f"  Lows: {len(swing_points.get('lows', []))}")
    
    # Get momentum metrics
    momentum_metrics = momentum_zigzag.get_momentum_metrics()
    print(f"Momentum Metrics:")
    print(f"  Average momentum: {momentum_metrics.get('avg_momentum', 0):.4f}")
    print(f"  Momentum volatility: {momentum_metrics.get('momentum_volatility', 0):.4f}")
    
    # Plot
    momentum_zigzag.plot(data)
    
    return results

def demonstrate_negative_volume_index():
    """Demonstrate Negative Volume Index indicator"""
    print("\n=== Negative Volume Index Demo ===")
    
    # Create sample data
    data = create_sample_data(120)
    
    # Create indicator
    nvi = create_negative_volume_index(ema_length=255)
    
    # Calculate
    results = nvi.calculate(data)
    print(f"Calculated NVI with EMA smoothing")
    
    # Get NVI values
    nvi_values = results.get('nvi', pd.Series())
    nvi_ema = results.get('nvi_ema', pd.Series())
    
    if not nvi_values.empty:
        print(f"NVI Statistics:")
        print(f"  Current NVI: {nvi_values.iloc[-1]:.4f}")
        print(f"  NVI range: {nvi_values.min():.4f} to {nvi_values.max():.4f}")
        print(f"  NVI EMA: {nvi_ema.iloc[-1]:.4f}")
    
    # Get signals
    signals = nvi.generate_signals(data)
    buy_signals = (signals == 1).sum()
    sell_signals = (signals == -1).sum()
    
    print(f"Signals:")
    print(f"  Buy signals: {buy_signals}")
    print(f"  Sell signals: {sell_signals}")
    
    # Plot
    nvi.plot(data)
    
    return results

def demonstrate_combined_analysis():
    """Demonstrate combining multiple indicators"""
    print("\n=== Combined Analysis Demo ===")
    
    # Create sample data
    data = create_sample_data(300)
    
    # Create multiple indicators
    indicators = {
        'fib_ribbon': create_fibonacci_ema_ribbon(),
        'zigzag': create_invincible_zigzag(),
        'momentum': create_momentum_zigzag(),
        'nvi': create_negative_volume_index()
    }
    
    # Calculate all indicators
    all_results = {}
    all_signals = {}
    
    for name, indicator in indicators.items():
        print(f"Calculating {name}...")
        results = indicator.calculate(data)
        signals = indicator.generate_signals(data)
        
        all_results[name] = results
        all_signals[name] = signals
    
    # Combine signals for consensus
    combined_signals = pd.DataFrame(all_signals, index=data.index)
    
    # Calculate consensus signal
    consensus = combined_signals.sum(axis=1)
    
    # Strong buy: 3+ indicators bullish
    strong_buy = (consensus >= 3).sum()
    # Strong sell: 3+ indicators bearish  
    strong_sell = (consensus <= -3).sum()
    # Mixed signals
    mixed = ((consensus > -3) & (consensus < 3)).sum()
    
    print(f"Consensus Analysis:")
    print(f"  Strong buy signals: {strong_buy}")
    print(f"  Strong sell signals: {strong_sell}")
    print(f"  Mixed signals: {mixed}")
    
    # Plot combined analysis
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Plot each indicator
    for i, (name, indicator) in enumerate(indicators.items()):
        ax = axes[i//2, i%2]
        
        # Plot price
        ax.plot(data.index, data['close'], label='Close', alpha=0.7)
        
        # Plot indicator-specific elements
        if name == 'fib_ribbon':
            results = all_results[name]
            for period in [5, 21, 89]:  # Key EMAs
                ema_key = f'ema_{period}'
                if ema_key in results:
                    ax.plot(data.index, results[ema_key], 
                           label=f'EMA {period}', alpha=0.8)
        
        ax.set_title(f'{name.replace("_", " ").title()}')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    return all_results, consensus

def main():
    """Run all demonstrations"""
    print("🚀 Python Indicators Demo")
    print("=" * 50)
    
    try:
        # Run individual demonstrations
        fib_results, fib_signals = demonstrate_fibonacci_ema_ribbon()
        zigzag_results = demonstrate_invincible_zigzag()
        momentum_results = demonstrate_momentum_zigzag()
        nvi_results = demonstrate_negative_volume_index()
        
        # Run combined analysis
        all_results, consensus = demonstrate_combined_analysis()
        
        print("\n✅ All demonstrations completed successfully!")
        print("\n📊 Summary:")
        print(f"  - Fibonacci EMA Ribbon: {len(fib_results)} EMA levels calculated")
        print(f"  - Invincible ZigZag: {len(zigzag_results)} percentage changes")
        print(f"  - Momentum ZigZag: {len(momentum_results)} momentum patterns")
        print(f"  - Negative Volume Index: {len(nvi_results)} NVI values")
        print(f"  - Combined Analysis: {len(all_results)} indicators integrated")
        
    except Exception as e:
        print(f"❌ Error during demonstration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 