"""
Fibonacci EMA Ribbon Indicator
Converted from Pine Script with enhanced functionality
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Any, Optional, Tuple
import logging

logger = logging.getLogger(__name__)

class FibonacciEMARibbon:
    """
    Fibonacci EMA Ribbon Indicator
    Converts Pine Script to Python with full functionality
    """
    
    def __init__(self):
        # Fibonacci EMA periods
        self.ema_periods = [5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584]
        self.colors = {
            5: 'red',
            8: 'orange', 
            13: 'yellow',
            21: 'green',
            34: 'blue',
            55: '#C227FF',  # RGB(194, 39, 255)
            89: '#FC09F0',  # RGB(252, 9, 240)
            144: 'purple',
            233: 'teal',
            377: 'maroon',
            610: 'navy',
            987: 'fuchsia',
            1597: 'lime',
            2584: 'aqua'
        }
        self.results = {}
    
    def calculate(self, data: pd.DataFrame) -> Dict[str, pd.Series]:
        """
        Calculate Fibonacci EMA Ribbon
        
        Pine Script equivalent:
        ema5 = ta.ema(close, 5)
        ema8 = ta.ema(close, 8)
        ...
        """
        try:
            close_prices = data['close']
            
            # Calculate all EMAs
            for period in self.ema_periods:
                ema_values = close_prices.ewm(span=period).mean()
                self.results[f'ema_{period}'] = ema_values
            
            logger.info(f"Calculated {len(self.ema_periods)} Fibonacci EMAs")
            return self.results
            
        except Exception as e:
            logger.error(f"Error calculating Fibonacci EMA Ribbon: {e}")
            return {}
    
    def get_trend_direction(self) -> pd.Series:
        """
        Determine trend direction based on EMA alignment
        """
        if not self.results:
            return pd.Series(dtype=float)
        
        # Check if EMAs are aligned (bullish: shorter > longer)
        ema_5 = self.results.get('ema_5', pd.Series())
        ema_21 = self.results.get('ema_21', pd.Series())
        ema_89 = self.results.get('ema_89', pd.Series())
        
        if ema_5.empty or ema_21.empty or ema_89.empty:
            return pd.Series(dtype=float)
        
        # Trend conditions
        bullish = (ema_5 > ema_21) & (ema_21 > ema_89)
        bearish = (ema_5 < ema_21) & (ema_21 < ema_89)
        
        trend = pd.Series(0, index=ema_5.index)
        trend[bullish] = 1
        trend[bearish] = -1
        
        return trend
    
    def get_support_resistance(self) -> Dict[str, pd.Series]:
        """
        Get support and resistance levels from EMA ribbon
        """
        if not self.results:
            return {}
        
        # Use longer EMAs as support/resistance
        support = self.results.get('ema_89', pd.Series())
        resistance = self.results.get('ema_21', pd.Series())
        
        return {
            'support': support,
            'resistance': resistance
        }
    
    def plot(self, data: pd.DataFrame, figsize: Tuple[int, int] = (15, 8)):
        """
        Plot Fibonacci EMA Ribbon
        """
        if not self.results:
            self.calculate(data)
        
        plt.figure(figsize=figsize)
        
        # Plot price
        plt.plot(data.index, data['close'], label='Close Price', color='black', alpha=0.7, linewidth=1)
        
        # Plot EMAs
        for period in self.ema_periods:
            ema_key = f'ema_{period}'
            if ema_key in self.results:
                plt.plot(data.index, self.results[ema_key], 
                        label=f'EMA {period}', 
                        color=self.colors[period], 
                        linewidth=1, 
                        alpha=0.8)
        
        plt.title('Fibonacci EMA Ribbon')
        plt.xlabel('Time')
        plt.ylabel('Price')
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """
        Generate trading signals based on EMA ribbon
        """
        if not self.results:
            self.calculate(data)
        
        trend = self.get_trend_direction()
        
        # Generate signals
        signals = pd.Series(0, index=data.index)
        
        # Buy signal: trend turns bullish
        buy_condition = (trend == 1) & (trend.shift(1) != 1)
        signals[buy_condition] = 1
        
        # Sell signal: trend turns bearish
        sell_condition = (trend == -1) & (trend.shift(1) != -1)
        signals[sell_condition] = -1
        
        return signals

# Factory function
def create_fibonacci_ema_ribbon() -> FibonacciEMARibbon:
    """Factory function to create Fibonacci EMA Ribbon indicator"""
    return FibonacciEMARibbon() 