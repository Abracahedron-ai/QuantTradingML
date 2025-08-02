"""
Invincible ZigZag - Candle Percentage Change Indicator
Converted from Pine Script with enhanced functionality
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Any, Optional, Tuple
import logging

logger = logging.getLogger(__name__)

class InvincibleZigZag:
    """
    Invincible ZigZag - Candle Percentage Change Indicator
    Converts Pine Script to Python with enhanced functionality
    """
    
    def __init__(self, decimal_places: int = 2, show_labels: bool = True,
                 label_offset_multiplier: float = 5.0):
        self.decimal_places = decimal_places
        self.show_labels = show_labels
        self.label_offset_multiplier = label_offset_multiplier
        self.results = {}
    
    def calculate(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Calculate Candle Percentage Change
        
        Pine Script equivalent:
        percentage_change = na(close[1]) ? na : ((close - close[1]) / close[1]) * 100
        """
        try:
            close_prices = data['close']
            open_prices = data['open']
            high_prices = data['high']
            low_prices = data['low']
            
            # Calculate percentage change between current and previous candle closes
            percentage_change = self._calculate_percentage_change(close_prices)
            
            # Determine candle direction and colors
            candle_direction = self._determine_candle_direction(close_prices, open_prices)
            
            # Calculate label positions with alternating heights
            label_positions = self._calculate_label_positions(high_prices, low_prices)
            
            # Generate labels
            labels = self._generate_labels(percentage_change, candle_direction, label_positions)
            
            # Calculate momentum metrics
            momentum_metrics = self._calculate_momentum_metrics(percentage_change)
            
            self.results = {
                'percentage_change': percentage_change,
                'candle_direction': candle_direction,
                'label_positions': label_positions,
                'labels': labels,
                'momentum_metrics': momentum_metrics,
                'signals': self._generate_signals(percentage_change, candle_direction)
            }
            
            logger.info("Calculated Invincible ZigZag - Candle Percentage Change")
            return self.results
            
        except Exception as e:
            logger.error(f"Error calculating Invincible ZigZag: {e}")
            return {}
    
    def _calculate_percentage_change(self, close_prices: pd.Series) -> pd.Series:
        """
        Calculate percentage change between current and previous candle closes
        
        Pine Script equivalent:
        percentage_change = na(close[1]) ? na : ((close - close[1]) / close[1]) * 100
        """
        # Calculate percentage change
        percentage_change = ((close_prices - close_prices.shift(1)) / close_prices.shift(1)) * 100
        
        # Handle NaN values (first candle)
        percentage_change.iloc[0] = np.nan
        
        return percentage_change
    
    def _determine_candle_direction(self, close_prices: pd.Series, open_prices: pd.Series) -> pd.Series:
        """
        Determine candle direction and colors
        
        Pine Script equivalent:
        textColor = close > open ? color.green : color.red
        """
        direction = pd.Series('neutral', index=close_prices.index)
        
        # Bullish candle (close > open)
        bullish = close_prices > open_prices
        direction[bullish] = 'bullish'
        
        # Bearish candle (close < open)
        bearish = close_prices < open_prices
        direction[bearish] = 'bearish'
        
        # Doji (close == open)
        doji = close_prices == open_prices
        direction[doji] = 'doji'
        
        return direction
    
    def _calculate_label_positions(self, high_prices: pd.Series, low_prices: pd.Series) -> pd.Series:
        """
        Calculate label positions with alternating heights
        
        Pine Script equivalent:
        verticalOffset = (bar_index % 2 == 0) ? syminfo.mintick * 5 : syminfo.mintick * 5
        """
        # Calculate minimum tick size (approximation)
        min_tick = (high_prices - low_prices).mean() * 0.001
        
        # Create alternating offset pattern
        label_positions = pd.Series(index=high_prices.index, dtype=float)
        
        for i in range(len(high_prices)):
            # Alternate between even and odd bar indices
            if i % 2 == 0:
                offset = min_tick * self.label_offset_multiplier
            else:
                offset = min_tick * self.label_offset_multiplier
            
            # Position label above the high
            label_positions.iloc[i] = high_prices.iloc[i] + offset
        
        return label_positions
    
    def _generate_labels(self, percentage_change: pd.Series, candle_direction: pd.Series, 
                        label_positions: pd.Series) -> List[Dict[str, Any]]:
        """
        Generate labels for percentage change display
        
        Pine Script equivalent:
        label.new(x = bar_index, y = high + verticalOffset, text = str.tostring(percentage_change, "#.##") + "%")
        """
        labels = []
        
        for i in range(1, len(percentage_change)):  # Start from 1 to ensure previous candle exists
            if not pd.isna(percentage_change.iloc[i]):
                label = {
                    'index': i,
                    'position': label_positions.iloc[i],
                    'text': f"{percentage_change.iloc[i]:.{self.decimal_places}f}%",
                    'direction': candle_direction.iloc[i],
                    'color': self._get_label_color(candle_direction.iloc[i]),
                    'percentage_change': percentage_change.iloc[i]
                }
                labels.append(label)
        
        return labels
    
    def _get_label_color(self, direction: str) -> str:
        """Get label color based on candle direction"""
        color_map = {
            'bullish': 'green',
            'bearish': 'red',
            'doji': 'gray',
            'neutral': 'black'
        }
        return color_map.get(direction, 'black')
    
    def _calculate_momentum_metrics(self, percentage_change: pd.Series) -> Dict[str, float]:
        """Calculate momentum metrics from percentage changes"""
        valid_changes = percentage_change.dropna()
        
        if len(valid_changes) == 0:
            return {}
        
        return {
            'mean_change': valid_changes.mean(),
            'std_change': valid_changes.std(),
            'max_gain': valid_changes.max(),
            'max_loss': valid_changes.min(),
            'volatility': valid_changes.std() / abs(valid_changes.mean()) if valid_changes.mean() != 0 else 0,
            'positive_ratio': (valid_changes > 0).sum() / len(valid_changes)
        }
    
    def _generate_signals(self, percentage_change: pd.Series, candle_direction: pd.Series) -> pd.Series:
        """Generate trading signals based on percentage change patterns"""
        signals = pd.Series(0, index=percentage_change.index)
        
        # Strong bullish signal: large positive percentage change
        strong_bullish = (percentage_change > percentage_change.rolling(20).mean() + 
                         percentage_change.rolling(20).std() * 2) & (candle_direction == 'bullish')
        signals[strong_bullish] = 2
        
        # Strong bearish signal: large negative percentage change
        strong_bearish = (percentage_change < percentage_change.rolling(20).mean() - 
                         percentage_change.rolling(20).std() * 2) & (candle_direction == 'bearish')
        signals[strong_bearish] = -2
        
        # Moderate bullish signal
        moderate_bullish = (percentage_change > 0) & (candle_direction == 'bullish')
        signals[moderate_bullish] = 1
        
        # Moderate bearish signal
        moderate_bearish = (percentage_change < 0) & (candle_direction == 'bearish')
        signals[moderate_bearish] = -1
        
        return signals
    
    def get_extreme_moves(self, threshold_percentile: float = 95) -> Dict[str, List[int]]:
        """Get extreme percentage moves"""
        if 'percentage_change' not in self.results:
            return {}
        
        percentage_change = self.results['percentage_change']
        valid_changes = percentage_change.dropna()
        
        if len(valid_changes) == 0:
            return {}
        
        # Calculate thresholds
        upper_threshold = valid_changes.quantile(threshold_percentile / 100)
        lower_threshold = valid_changes.quantile((100 - threshold_percentile) / 100)
        
        # Find extreme moves
        extreme_gains = percentage_change[percentage_change > upper_threshold].index.tolist()
        extreme_losses = percentage_change[percentage_change < lower_threshold].index.tolist()
        
        return {
            'extreme_gains': extreme_gains,
            'extreme_losses': extreme_losses,
            'upper_threshold': upper_threshold,
            'lower_threshold': lower_threshold
        }
    
    def get_momentum_divergence(self, price: pd.Series, lookback: int = 20) -> Dict[str, List[int]]:
        """Detect momentum divergence between price and percentage change"""
        if 'percentage_change' not in self.results:
            return {}
        
        percentage_change = self.results['percentage_change']
        
        # Calculate rolling averages
        price_ma = price.rolling(lookback).mean()
        change_ma = percentage_change.rolling(lookback).mean()
        
        # Detect divergences
        bullish_divergence = []
        bearish_divergence = []
        
        for i in range(lookback, len(price)):
            # Bullish divergence: price makes lower low, percentage change makes higher low
            if (price.iloc[i] < price.iloc[i-lookback] and 
                percentage_change.iloc[i] > percentage_change.iloc[i-lookback]):
                bullish_divergence.append(i)
            
            # Bearish divergence: price makes higher high, percentage change makes lower high
            elif (price.iloc[i] > price.iloc[i-lookback] and 
                  percentage_change.iloc[i] < percentage_change.iloc[i-lookback]):
                bearish_divergence.append(i)
        
        return {
            'bullish_divergence': bullish_divergence,
            'bearish_divergence': bearish_divergence
        }
    
    def plot(self, data: pd.DataFrame, figsize: Tuple[int, int] = (15, 10)):
        """
        Plot the Invincible ZigZag indicator
        """
        if not self.results:
            self.calculate(data)
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize, gridspec_kw={'height_ratios': [3, 1]})
        
        # Plot 1: Price with percentage change labels
        ax1.plot(data.index, data['close'], label='Close Price', color='black', alpha=0.7)
        
        # Add percentage change labels
        if self.show_labels and 'labels' in self.results:
            for label in self.results['labels']:
                if label['index'] < len(data):
                    color = label['color']
                    ax1.annotate(label['text'], 
                               xy=(data.index[label['index']], label['position']),
                               xytext=(0, 10), textcoords='offset points',
                               ha='center', va='bottom',
                               color=color, fontsize=8,
                               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))
        
        ax1.set_title('Invincible ZigZag - Candle Percentage Change')
        ax1.set_ylabel('Price')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Plot 2: Percentage change over time
        if 'percentage_change' in self.results:
            percentage_change = self.results['percentage_change']
            colors = ['green' if x > 0 else 'red' if x < 0 else 'gray' 
                     for x in percentage_change]
            
            ax2.bar(data.index, percentage_change, color=colors, alpha=0.7)
            ax2.axhline(y=0, color='black', linestyle='-', alpha=0.5)
            ax2.set_ylabel('Percentage Change (%)')
            ax2.set_xlabel('Time')
            ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def get_summary_statistics(self) -> Dict[str, Any]:
        """Get summary statistics of percentage changes"""
        if 'momentum_metrics' not in self.results:
            return {}
        
        metrics = self.results['momentum_metrics']
        
        # Add additional statistics
        if 'percentage_change' in self.results:
            percentage_change = self.results['percentage_change']
            valid_changes = percentage_change.dropna()
            
            metrics.update({
                'total_candles': len(percentage_change),
                'valid_candles': len(valid_changes),
                'bullish_candles': (self.results['candle_direction'] == 'bullish').sum(),
                'bearish_candles': (self.results['candle_direction'] == 'bearish').sum(),
                'doji_candles': (self.results['candle_direction'] == 'doji').sum(),
                'largest_gain': valid_changes.max() if len(valid_changes) > 0 else 0,
                'largest_loss': valid_changes.min() if len(valid_changes) > 0 else 0,
                'avg_gain': valid_changes[valid_changes > 0].mean() if len(valid_changes[valid_changes > 0]) > 0 else 0,
                'avg_loss': valid_changes[valid_changes < 0].mean() if len(valid_changes[valid_changes < 0]) > 0 else 0
            })
        
        return metrics

# Factory function
def create_invincible_zigzag(decimal_places: int = 2, show_labels: bool = True,
                           label_offset_multiplier: float = 5.0) -> InvincibleZigZag:
    """Factory function to create Invincible ZigZag indicator"""
    return InvincibleZigZag(decimal_places=decimal_places, show_labels=show_labels,
                          label_offset_multiplier=label_offset_multiplier) 