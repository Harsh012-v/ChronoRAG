from datetime import datetime, timedelta
import sys
import os

# Add the app directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.temporal import TemporalDecay, apply_temporal_weighting

def test_decay_functions():
    print("Testing Decay Functions...")
    # Fresh (0 days)
    print(f"Fast decay (0 days): {TemporalDecay.fast_decay(0)}")
    print(f"Medium decay (0 days): {TemporalDecay.medium_decay(0)}")
    
    # 7 days old
    print(f"Fast decay (7 days): {TemporalDecay.fast_decay(7):.4f} (Expect ~0.5)")
    
    # 30 days old
    print(f"Fast decay (30 days): {TemporalDecay.fast_decay(30):.4f} (Expect ~0.05)")
    print(f"Medium decay (30 days): {TemporalDecay.medium_decay(30):.4f} (Expect ~0.88)")

def test_weighting():
    print("\nTesting Temporal Weighting...")
    now = datetime.now()
    results = [
        {
            'score': 0.9,
            'metadata': {
                'published_date': (now - timedelta(days=60)).isoformat(),
                'content_type': 'tech_news',
                'title': 'Stale Tech News'
            },
            'text': 'Some old tech news'
        },
        {
            'score': 0.8,
            'metadata': {
                'published_date': (now - timedelta(days=2)).isoformat(),
                'content_type': 'tech_news',
                'title': 'Fresh Tech News'
            },
            'text': 'Some fresh tech news'
        }
    ]
    
    weighted = apply_temporal_weighting(results)
    
    for r in weighted:
        print(f"Title: {r['metadata']['title']}")
        print(f"  Similarity Score: {r['score']:.4f}")
        print(f"  Temporal Weight: {r['temporal_weight']:.4f}")
        print(f"  Final Score: {r['final_score']:.4f}")
        print("-" * 20)

if __name__ == "__main__":
    test_decay_functions()
    test_weighting()
