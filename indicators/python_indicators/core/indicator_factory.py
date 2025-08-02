"""
Indicator Factory
Factory pattern for creating indicators with consistent interface
"""

import pandas as pd
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class IndicatorFactory:
    """
    Factory for creating indicators with consistent interface
    """
    
    def __init__(self):
        self.indicators = {}
        self._register_default_indicators()
    
    def _register_default_indicators(self):
        """Register all available indicators"""
        try:
            from ..fibonacci_ema_ribbon import create_fibonacci_ema_ribbon
            from ..momentum_zigzag import create_momentum_zigzag
            from ..negative_volume_index import create_negative_volume_index
            from ..harmonic_pattern_trend_finder import create_harmonic_pattern_finder
            from ..support_resistance_breaks import create_support_resistance_breaks
            from ..supertrend_pivot_points import create_supertrend_pivot_points
            from ..scalping_pullback import create_scalping_pullback
            from ..market_cipher_b import create_market_cipher_b
            from ..mean_revision_channel import create_mean_revision_channel
            from ..jlines_4cycle import create_jlines_4cycle
            from ..risk_management import create_risk_management_chart
            from ..invincible_zigzag import create_invincible_zigzag
            
            self.indicators.update({
                'fibonacci_ema_ribbon': create_fibonacci_ema_ribbon,
                'momentum_zigzag': create_momentum_zigzag,
                'negative_volume_index': create_negative_volume_index,
                'harmonic_pattern_finder': create_harmonic_pattern_finder,
                'support_resistance_breaks': create_support_resistance_breaks,
                'supertrend_pivot_points': create_supertrend_pivot_points,
                'scalping_pullback': create_scalping_pullback,
                'market_cipher_b': create_market_cipher_b,
                'mean_revision_channel': create_mean_revision_channel,
                'jlines_4cycle': create_jlines_4cycle,
                'risk_management': create_risk_management_chart,
                'invincible_zigzag': create_invincible_zigzag
            })
            
        except ImportError as e:
            logger.warning(f"Some indicators not available: {e}")
    
    def register_indicator(self, name: str, factory_func):
        """Register a new indicator"""
        self.indicators[name] = factory_func
        logger.info(f"Registered indicator: {name}")
    
    def create(self, name: str, **kwargs):
        """Create an indicator by name"""
        if name not in self.indicators:
            raise ValueError(f"Indicator '{name}' not found. Available: {list(self.indicators.keys())}")
        
        try:
            return self.indicators[name](**kwargs)
        except Exception as e:
            logger.error(f"Error creating indicator '{name}': {e}")
            raise
    
    def list_indicators(self):
        """List all available indicators"""
        return list(self.indicators.keys())
    
    def get_indicator_info(self, name: str) -> Dict[str, Any]:
        """Get information about an indicator"""
        if name not in self.indicators:
            return {}
        
        indicator = self.indicators[name]
        return {
            'name': name,
            'factory_func': indicator.__name__,
            'docstring': indicator.__doc__ or "No documentation available"
        }
    
    def batch_create(self, indicators_config: Dict[str, Dict[str, Any]]):
        """Create multiple indicators at once"""
        results = {}
        
        for name, config in indicators_config.items():
            try:
                results[name] = self.create(name, **config)
                logger.info(f"Created indicator: {name}")
            except Exception as e:
                logger.error(f"Failed to create indicator '{name}': {e}")
                results[name] = None
        
        return results
    
    def validate_data(self, data: pd.DataFrame) -> bool:
        """Validate that data has required columns"""
        required_columns = ['open', 'high', 'low', 'close']
        
        if not all(col in data.columns for col in required_columns):
            missing = [col for col in required_columns if col not in data.columns]
            logger.error(f"Missing required columns: {missing}")
            return False
        
        if len(data) == 0:
            logger.error("Data is empty")
            return False
        
        return True

# Global factory instance
indicator_factory = IndicatorFactory() 