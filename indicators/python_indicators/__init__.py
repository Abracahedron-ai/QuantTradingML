"""
Python Indicators - Single Source of Truth
Converted Pine Script indicators with enhanced functionality
"""

# Core utilities
from .core.pine_converter import PineToPythonConverter, pine_converter
from .core.indicator_factory import IndicatorFactory

# Fibonacci-based indicators
from .fibonacci_ema_ribbon import FibonacciEMARibbon, create_fibonacci_ema_ribbon

# Momentum indicators
from .momentum_zigzag import MomentumZigZag, create_momentum_zigzag
from .negative_volume_index import NegativeVolumeIndex, create_negative_volume_index

# Pattern recognition indicators
from .harmonic_pattern_trend_finder import HarmonicPatternTrendFinder, create_harmonic_pattern_finder
from .support_resistance_breaks import SupportResistanceBreaks, create_support_resistance_breaks

# Trend following indicators
from .supertrend_pivot_points import SupertrendPivotPoints, create_supertrend_pivot_points
from .scalping_pullback import ScalpingPullback, create_scalping_pullback

# Advanced indicators
from .market_cipher_b import MarketCipherB, create_market_cipher_b
from .mean_revision_channel import MeanRevisionChannel, create_mean_revision_channel
from .jlines_4cycle import JLines4Cycle, create_jlines_4cycle

# Risk management
from .risk_management import RiskManagementChart, create_risk_management_chart

# Utility indicators
from .invincible_zigzag import InvincibleZigZag, create_invincible_zigzag

# Version info
__version__ = "1.0.0"
__author__ = "QuantTradingML Team"

# All available indicators
__all__ = [
    # Core utilities
    "PineToPythonConverter",
    "pine_converter",
    "IndicatorFactory",
    
    # Fibonacci indicators
    "FibonacciEMARibbon",
    "create_fibonacci_ema_ribbon",
    
    # Momentum indicators
    "MomentumZigZag",
    "create_momentum_zigzag",
    "NegativeVolumeIndex",
    "create_negative_volume_index",
    
    # Pattern recognition
    "HarmonicPatternTrendFinder",
    "create_harmonic_pattern_finder",
    "SupportResistanceBreaks",
    "create_support_resistance_breaks",
    
    # Trend following
    "SupertrendPivotPoints",
    "create_supertrend_pivot_points",
    "ScalpingPullback",
    "create_scalping_pullback",
    
    # Advanced indicators
    "MarketCipherB",
    "create_market_cipher_b",
    "MeanRevisionChannel",
    "create_mean_revision_channel",
    "JLines4Cycle",
    "create_jlines_4cycle",
    
    # Risk management
    "RiskManagementChart",
    "create_risk_management_chart",
    
    # Utility indicators
    "InvincibleZigZag",
    "create_invincible_zigzag"
]

# Quick access dictionary
INDICATORS = {
    "fibonacci_ema_ribbon": create_fibonacci_ema_ribbon,
    "momentum_zigzag": create_momentum_zigzag,
    "negative_volume_index": create_negative_volume_index,
    "harmonic_pattern_finder": create_harmonic_pattern_finder,
    "support_resistance_breaks": create_support_resistance_breaks,
    "supertrend_pivot_points": create_supertrend_pivot_points,
    "scalping_pullback": create_scalping_pullback,
    "market_cipher_b": create_market_cipher_b,
    "mean_revision_channel": create_mean_revision_channel,
    "jlines_4cycle": create_jlines_4cycle,
    "risk_management": create_risk_management_chart,
    "invincible_zigzag": create_invincible_zigzag
}

def get_indicator(name: str):
    """Get indicator by name"""
    return INDICATORS.get(name)

def list_indicators():
    """List all available indicators"""
    return list(INDICATORS.keys())

def create_indicator(name: str, **kwargs):
    """Create indicator by name with parameters"""
    if name in INDICATORS:
        return INDICATORS[name](**kwargs)
    else:
        raise ValueError(f"Indicator '{name}' not found. Available: {list_indicators()}") 