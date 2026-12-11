import numpy as np
import pandas as pd
from sklearn.metrics import precision_recall_fscore_support
from sklearn.metrics.pairwise import euclidean_distances, cosine_distances
from scipy.optimize import linear_sum_assignment

def run(n=500, seed=42):
    rng=np.random.default_rng(seed)
    x=rng.normal(size=(n,8))
    ids=rng.choice(n,int(n*.7),replace=False)
    y=x[ids]+rng.normal(0,.15,(len(ids),8))
    d=euclidean_distances(x,y)
    a,b=linear_sum_assignment(d)
    accepted=d[a,b]<1.2
    pairs=pd.DataFrame({'tv_id':a,'digital_id':b,'distance':d[a,b],'cosine_distance':cosine_distances(x,y)[a,b],'accepted':accepted,'correct':a==ids[b]})
    tp=int((accepted & (a==ids[b])).sum())
    p=tp/max(1,int(accepted.sum())); r=tp/len(ids)
    metrics={'precision':p,'recall':r,'f1':2*p*r/max(p+r,1e-9),'estimated_reach':n+len(ids)-int(accepted.sum()),'true_reach':n}
    return metrics,pairs
