import pandas as pd
from model import run

def test_metrics_and_reach():
    metrics,pairs=run(n=100)
    assert len(pairs)==70
    assert pairs.tv_id.is_unique
    assert pairs.digital_id.is_unique
    assert metrics['true_reach']==100
    assert metrics['estimated_reach']==170-int(pairs.accepted.sum())
    for key in ('precision','recall','f1'):
        assert 0<=metrics[key]<=1
    assert metrics['recall']>.8

def test_reproducibility():
    a,x=run(n=100,seed=42)
    b,y=run(n=100,seed=42)
    assert a==b
    pd.testing.assert_frame_equal(x,y)
