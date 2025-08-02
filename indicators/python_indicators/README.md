# Python Indicators - Single Source of Truth

Converted Pine Script indicators with enhanced functionality for the QuantTradingML project.

## 🎯 Overview

This package contains Python conversions of all Pine Script indicators from the `pinescripts/` directory, enhanced with additional functionality, better performance, and integration capabilities.

## 📁 Structure

```
python_indicators/
├── __init__.py              # Main package with all imports
├── core/                    # Core utilities
│   ├── __init__.py
│   ├── pine_converter.py    # Pine Script to Python converter
│   └── indicator_factory.py # Factory pattern for indicators
├── fibonacci_ema_ribbon.py  # Fibonacci EMA Ribbon
├── momentum_zigzag.py       # Momentum ZigZag
├── negative_volume_index.py # Negative Volume Index
├── harmonic_pattern_trend_finder.py # Harmonic Pattern Trend Finder
├── support_resistance_breaks.py # Support/Resistance with Breaks
├── supertrend_pivot_points.py # Supertrend Pivot Points
├── scalping_pullback.py     # Scalping Pullback Tool
├── market_cipher_b.py       # Market Cipher B
├── mean_revision_channel.py # Mean Revision Channel
├── jlines_4cycle.py         # J-Lines 4-Cycle
├── risk_management.py       # Risk Management Chart
└── invincible_zigzag.py     # Invincible ZigZag
```

## 🚀 Quick Start

### Basic Usage

```python
import pandas as pd
from indicators.python_indicators import create_fibonacci_ema_ribbon, create_invincible_zigzag

# Load your data
data = pd.read_csv('market_data.csv')

# Create indicators
fib_ribbon = create_fibonacci_ema_ribbon()
zigzag = create_invincible_zigzag()

# Calculate indicators
fib_results = fib_ribbon.calculate(data)
zigzag_results = zigzag.calculate(data)

# Get signals
fib_signals = fib_ribbon.generate_signals(data)
zigzag_signals = zigzag.get_signals()

# Plot results
fib_ribbon.plot(data)
zigzag.plot(data)
```

### Using the Factory

```python
from indicators.python_indicators import indicator_factory

# Create multiple indicators at once
indicators_config = {
    'fibonacci_ema_ribbon': {},
    'invincible_zigzag': {'decimal_places': 3},
    'supertrend_pivot_points': {'pivot_period': 3, 'atr_factor': 2.5}
}

indicators = indicator_factory.batch_create(indicators_config)

# Use indicators
for name, indicator in indicators.items():
    if indicator:
        results = indicator.calculate(data)
        print(f"{name}: {len(results)} results")
```

### Using the Main Package

```python
from indicators.python_indicators import create_indicator, list_indicators

# List all available indicators
print(list_indicators())

# Create any indicator by name
indicator = create_indicator('fibonacci_ema_ribbon')
results = indicator.calculate(data)
```

## 📊 Available Indicators

### 1. Fibonacci EMA Ribbon
- **Purpose**: Trend analysis using Fibonacci-based EMA periods
- **Key Features**: 14 EMA levels, trend direction detection, support/resistance
- **Usage**: `create_fibonacci_ema_ribbon()`

### 2. Invincible ZigZag
- **Purpose**: Candle percentage change analysis
- **Key Features**: Percentage change calculation, momentum metrics, divergence detection
- **Usage**: `create_invincible_zigzag(decimal_places=2)`

### 3. Momentum ZigZag
- **Purpose**: ZigZag pattern detection with momentum analysis
- **Key Features**: Swing point detection, momentum calculation, signal generation
- **Usage**: `create_momentum_zigzag(deviation=5.0, depth=10)`

### 4. Negative Volume Index
- **Purpose**: Volume-based momentum indicator
- **Key Features**: NVI calculation, divergence detection, trading signals
- **Usage**: `create_negative_volume_index(ema_length=255)`

### 5. Harmonic Pattern Trend Finder
- **Purpose**: Harmonic pattern detection with trend following
- **Key Features**: Pattern recognition, entry/exit levels, trend direction
- **Usage**: `create_harmonic_pattern_finder(base_type='CD', entry_percent=30)`

### 6. Support/Resistance with Breaks
- **Purpose**: Dynamic support and resistance levels with break detection
- **Key Features**: Pivot point detection, volume confirmation, break signals
- **Usage**: `create_support_resistance_breaks(left_bars=15, right_bars=15)`

### 7. Supertrend Pivot Points
- **Purpose**: Supertrend indicator with pivot point integration
- **Key Features**: ATR-based bands, trend detection, trailing stops
- **Usage**: `create_supertrend_pivot_points(pivot_period=2, atr_factor=3.0)`

### 8. Scalping Pullback
- **Purpose**: Scalping tool for pullback trading
- **Key Features**: EMA ribbon, PAC channel, fractal detection, pullback signals
- **Usage**: `create_scalping_pullback(hi_lo_length=34, fast_ema_length=89)`

### 9. Market Cipher B
- **Purpose**: Advanced market analysis with multiple indicators
- **Key Features**: WaveTrend, RSI, MFI, Stochastic, divergence detection
- **Usage**: `create_market_cipher_b(wt_channel_len=9, rsi_length=14)`

### 10. Mean Revision Channel
- **Purpose**: Mean reversion analysis with dynamic channels
- **Key Features**: Multiple filter types, inner/outer channels, MTF analysis
- **Usage**: `create_mean_revision_channel(length=200, inner_mult=1.0)`

### 11. J-Lines 4-Cycle
- **Purpose**: Multi-timeframe cycle analysis
- **Key Features**: 4-cycle engine, trend detection, signal generation
- **Usage**: `create_jlines_4cycle(pivot_left=5, pivot_right=5)`

### 12. Risk Management Chart
- **Purpose**: Monte Carlo risk analysis
- **Key Features**: Scenario simulation, risk metrics, position sizing
- **Usage**: `create_risk_management_chart(start_equity=1000, win_probability=55)`

## 🔧 Advanced Usage

### Custom Indicator Creation

```python
from indicators.python_indicators.core.indicator_factory import IndicatorFactory

# Create custom indicator
def create_custom_indicator(param1=10, param2=20):
    # Your custom indicator logic here
    pass

# Register with factory
factory = IndicatorFactory()
factory.register_indicator('custom_indicator', create_custom_indicator)

# Use custom indicator
custom = factory.create('custom_indicator', param1=15, param2=25)
```

### Integration with ML Models

```python
from indicators.python_indicators import create_indicator

# Create indicators for feature engineering
indicators = [
    create_indicator('fibonacci_ema_ribbon'),
    create_indicator('invincible_zigzag'),
    create_indicator('market_cipher_b')
]

# Calculate features
features = {}
for indicator in indicators:
    results = indicator.calculate(data)
    features.update(results)

# Use features for ML model
import pandas as pd
feature_df = pd.DataFrame(features)
```

### Performance Optimization

```python
# Batch processing for multiple timeframes
timeframes = ['1m', '5m', '15m', '1h', '4h']
indicators = {}

for tf in timeframes:
    tf_data = load_data_for_timeframe(tf)
    indicators[tf] = {
        'fib': create_indicator('fibonacci_ema_ribbon').calculate(tf_data),
        'zigzag': create_indicator('invincible_zigzag').calculate(tf_data)
    }
```

## 📈 Visualization

All indicators include built-in plotting capabilities:

```python
# Basic plotting
indicator.plot(data)

# Custom plotting
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Plot multiple indicators
indicators = ['fibonacci_ema_ribbon', 'invincible_zigzag', 'market_cipher_b', 'supertrend_pivot_points']

for i, name in enumerate(indicators):
    indicator = create_indicator(name)
    results = indicator.calculate(data)
    
    ax = axes[i//2, i%2]
    # Custom plotting logic here
```

## 🧪 Testing

```python
# Test indicator functionality
def test_indicator():
    # Create sample data
    data = pd.DataFrame({
        'open': [100, 101, 102, 103, 104],
        'high': [102, 103, 104, 105, 106],
        'low': [99, 100, 101, 102, 103],
        'close': [101, 102, 103, 104, 105],
        'volume': [1000, 1100, 1200, 1300, 1400]
    })
    
    # Test indicator
    indicator = create_indicator('fibonacci_ema_ribbon')
    results = indicator.calculate(data)
    
    assert len(results) > 0, "Indicator should return results"
    print("Test passed!")

test_indicator()
```

## 🔄 Migration from Pine Script

### Pine Script to Python Mapping

| Pine Script | Python Equivalent |
|-------------|-------------------|
| `ta.ema(close, 14)` | `close.ewm(span=14).mean()` |
| `ta.rsi(close, 14)` | `calculate_rsi(close, 14)` |
| `math.abs(x)` | `abs(x)` |
| `na` | `np.nan` |
| `nz(x, 0)` | `x.fillna(0)` |

### Common Conversions

```python
# Pine Script: ema5 = ta.ema(close, 5)
# Python:
ema5 = close_prices.ewm(span=5).mean()

# Pine Script: rsi = ta.rsi(close, 14)
# Python:
def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

# Pine Script: crossover(ema1, ema2)
# Python:
crossover = (ema1 > ema2) & (ema1.shift(1) <= ema2.shift(1))
```

## 📚 API Reference

### Core Classes

- `PineToPythonConverter`: Core conversion utilities
- `IndicatorFactory`: Factory pattern for indicator creation
- `FibonacciEMARibbon`: Fibonacci EMA Ribbon indicator
- `InvincibleZigZag`: Candle percentage change indicator
- `MomentumZigZag`: Momentum ZigZag indicator
- `NegativeVolumeIndex`: Negative Volume Index indicator
- `HarmonicPatternTrendFinder`: Harmonic pattern detection
- `SupportResistanceBreaks`: Support/Resistance with breaks
- `SupertrendPivotPoints`: Supertrend with pivot points
- `ScalpingPullback`: Scalping pullback tool
- `MarketCipherB`: Market Cipher B indicator
- `MeanRevisionChannel`: Mean revision channel
- `JLines4Cycle`: J-Lines 4-cycle engine
- `RiskManagementChart`: Risk management chart

### Common Methods

All indicators implement these common methods:

- `calculate(data)`: Calculate indicator values
- `generate_signals(data)`: Generate trading signals
- `plot(data)`: Visualize indicator results
- `get_results()`: Get calculated results

## 🤝 Contributing

To add new indicators:

1. Convert Pine Script to Python
2. Create indicator class with standard interface
3. Add factory function
4. Update `__init__.py` imports
5. Add documentation
6. Test thoroughly

## 📄 License

This package is part of the QuantTradingML project and follows the same licensing terms.

## 🆘 Support

For issues or questions:
1. Check the documentation
2. Review the Pine Script original
3. Test with sample data
4. Create detailed issue report

---

**Single Source of Truth**: All Python indicators are centralized in this package for consistent access and maintenance across the QuantTradingML project. 