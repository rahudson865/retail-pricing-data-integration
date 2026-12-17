import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pandas as pd
import pytest
from pipeline import normalize,reconcile

def sample():
    return pd.DataFrame({'Date':[1515283200000],'region':['NewYork'],'type':['conventional'],'AveragePrice':[1.12],'Total Volume':[46880.05]})
def test_epoch():
    assert normalize(sample(),'a').date.iloc[0]=='2018-01-07'
def test_duplicate():
    with pytest.raises(ValueError): normalize(pd.concat([sample(),sample()]),'a')
def test_negative():
    f=sample();f['AveragePrice']=-1
    with pytest.raises(ValueError): normalize(f,'a')
def test_reconcile():
    a=normalize(sample(),'a');assert reconcile(a,a).match.all()
def test_mismatch():
    a=normalize(sample(),'a');b=a.copy();b['average_price']=2
    assert not reconcile(a,b).match.any()
def test_missing_key():
    a=normalize(sample(),'a');assert not reconcile(a,a.iloc[:0]).match.any()
