"""
Pine Script to Python Converter
Core utility for converting Pine Script indicators to Python
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
import logging

logger = logging.getLogger(__name__)

class PineToPythonConverter:
    """Convert Pine Script to Python"""
    
    def __init__(self):
        # Pine Script to Python function mappings
        self.function_mappings = {
            'ta.sma': 'pandas.Series.rolling().mean()',
            'ta.ema': 'pandas.Series.ewm().mean()',
            'ta.rsi': 'self._calculate_rsi',
            'ta.macd': 'self._calculate_macd',
            'ta.bb': 'self._calculate_bollinger_bands',
            'ta.stoch': 'self._calculate_stochastic',
            'math.abs': 'abs',
            'math.log': 'np.log',
            'math.exp': 'np.exp',
            'math.max': 'max',
            'math.min': 'min',
            'math.round': 'round',
            'math.random': 'np.random.random',
            'str.tostring': 'str',
            'na': 'np.nan',
            'nz': 'self._nz',
            'fixnan': 'self._fixnan',
            'pivothigh': 'self._pivothigh',
            'pivotlow': 'self._pivotlow',
            'change': 'self._change',
            'crossover': 'self._crossover',
            'crossunder': 'self._crossunder',
            'roc': 'self._roc',
            'iff': 'self._iff'
        }
    
    def _sma(self, series: pd.Series, period: int) -> pd.Series:
        """Simple Moving Average"""
        return series.rolling(window=period).mean()
    
    def _ema(self, series: pd.Series, period: int) -> pd.Series:
        """Exponential Moving Average"""
        return series.ewm(span=period).mean()
    
    def _rsi(self, series: pd.Series, period: int) -> pd.Series:
        """Relative Strength Index"""
        delta = series.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))
    
    def _macd(self, series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """MACD indicator"""
        ema_fast = series.ewm(span=fast).mean()
        ema_slow = series.ewm(span=slow).mean()
        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal).mean()
        histogram = macd_line - signal_line
        return macd_line, signal_line, histogram
    
    def _bollinger_bands(self, series: pd.Series, period: int = 20, std_dev: float = 2) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """Bollinger Bands"""
        sma = series.rolling(window=period).mean()
        std = series.rolling(window=period).std()
        upper = sma + (std * std_dev)
        lower = sma - (std * std_dev)
        return upper, sma, lower
    
    def _stochastic(self, high: pd.Series, low: pd.Series, close: pd.Series, k_period: int = 14, d_period: int = 3) -> Tuple[pd.Series, pd.Series]:
        """Stochastic Oscillator"""
        lowest_low = low.rolling(window=k_period).min()
        highest_high = high.rolling(window=k_period).max()
        k_percent = 100 * ((close - lowest_low) / (highest_high - lowest_low))
        d_percent = k_percent.rolling(window=d_period).mean()
        return k_percent, d_percent
    
    def _nz(self, series: pd.Series, replacement: float = 0) -> pd.Series:
        """Replace NaN values"""
        return series.fillna(replacement)
    
    def _fixnan(self, series: pd.Series) -> pd.Series:
        """Fix NaN values by forward filling"""
        return series.fillna(method='ffill')
    
    def _pivothigh(self, series: pd.Series, left_bars: int, right_bars: int) -> pd.Series:
        """Find pivot highs"""
        pivots = pd.Series(index=series.index, dtype=float)
        
        for i in range(left_bars, len(series) - right_bars):
            if all(series.iloc[i] >= series.iloc[i-j] for j in range(1, left_bars+1)) and \
               all(series.iloc[i] >= series.iloc[i+j] for j in range(1, right_bars+1)):
                pivots.iloc[i] = series.iloc[i]
        
        return pivots
    
    def _pivotlow(self, series: pd.Series, left_bars: int, right_bars: int) -> pd.Series:
        """Find pivot lows"""
        pivots = pd.Series(index=series.index, dtype=float)
        
        for i in range(left_bars, len(series) - right_bars):
            if all(series.iloc[i] <= series.iloc[i-j] for j in range(1, left_bars+1)) and \
               all(series.iloc[i] <= series.iloc[i+j] for j in range(1, right_bars+1)):
                pivots.iloc[i] = series.iloc[i]
        
        return pivots
    
    def _change(self, series: pd.Series) -> pd.Series:
        """Check if value changed from previous"""
        return series != series.shift(1)
    
    def _crossover(self, series1: pd.Series, series2: pd.Series) -> pd.Series:
        """Check if series1 crosses over series2"""
        return (series1 > series2) & (series1.shift(1) <= series2.shift(1))
    
    def _crossunder(self, series1: pd.Series, series2: pd.Series) -> pd.Series:
        """Check if series1 crosses under series2"""
        return (series1 < series2) & (series1.shift(1) >= series2.shift(1))
    
    def _roc(self, series: pd.Series, period: int) -> pd.Series:
        """Rate of Change"""
        return ((series - series.shift(period)) / series.shift(period)) * 100
    
    def _iff(self, condition: pd.Series, true_value: Any, false_value: Any) -> pd.Series:
        """If-then-else function"""
        return pd.Series(np.where(condition, true_value, false_value), index=condition.index)

# Global converter instance
pine_converter = PineToPythonConverter() 