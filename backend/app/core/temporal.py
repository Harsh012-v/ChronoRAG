import numpy as np
from datetime import datetime
from typing import Dict, Callable

class TemporalDecay:
    """Different decay functions for different content types"""
    
    @staticmethod
    def fast_decay(days_old: int) -> float:
        """For tech news, stocks, weather (half-life: approx 7 days)"""
        return float(np.exp(-0.1 * days_old))
    
    @staticmethod
    def medium_decay(days_old: int) -> float:
        """For research, policies (half-life: approx 180 days)"""
        return float(np.exp(-0.004 * days_old))
    
    @staticmethod
    def slow_decay(days_old: int) -> float:
        """For historical facts (half-life: approx 3650 days)"""
        return float(np.exp(-0.0002 * days_old))
    
    @staticmethod
    def no_decay(days_old: int) -> float:
        """For timeless facts"""
        return 1.0
    
    @staticmethod
    def get_decay_factor(content_type: str, published_date: datetime) -> float:
        """Auto-select decay function based on content type"""
        days_old = (datetime.now() - published_date).days
        if days_old < 0: days_old = 0
        
        decay_map: Dict[str, Callable[[int], float]] = {
            'tech_news': TemporalDecay.fast_decay,
            'finance': TemporalDecay.fast_decay,
            'research': TemporalDecay.medium_decay,
            'policy': TemporalDecay.medium_decay,
            'history': TemporalDecay.slow_decay,
            'science': TemporalDecay.slow_decay,
        }
        
        decay_func = decay_map.get(content_type, TemporalDecay.medium_decay)
        return decay_func(days_old)

def apply_temporal_weighting(results, query_context=None):
    """
    Adjust retrieval scores based on temporal relevance.
    results is expected to be a list of dicts with 'score', 'metadata' (containing 'published_date' and 'content_type')
    """
    weighted_results = []
    
    for result in results:
        similarity_score = result.get('score', 0.0)
        metadata = result.get('metadata', {})
        published_date_str = metadata.get('published_date')
        content_type = metadata.get('content_type', 'general')
        
        try:
            if isinstance(published_date_str, str):
                published_date = datetime.fromisoformat(published_date_str.replace('Z', '+00:00'))
            else:
                published_date = published_date_str
        except Exception:
            published_date = datetime.now() # Fallback
            
        # Get temporal decay factor
        decay_factor = TemporalDecay.get_decay_factor(content_type, published_date)
        
        # Combine similarity with temporal relevance
        # Weighted formula: 60% similarity + 40% temporal decay
        final_score = similarity_score * (0.6 + 0.4 * decay_factor)
        
        result['temporal_weight'] = decay_factor
        result['final_score'] = final_score
        result['days_old'] = (datetime.now() - published_date).days
        
        weighted_results.append(result)
    
    # Re-rank by final score
    return sorted(weighted_results, key=lambda x: x['final_score'], reverse=True)
