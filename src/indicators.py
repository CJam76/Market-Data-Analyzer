import pandas as pd
import data_loader as dl
from pathlib import Path
import matplotlib.pyplot as plt

def simple_returns():
    df = dl.load_market_data()
    rt = 0
    pt = df['Close'].shift(1)
    pt_1 = df['Close']
    return pt_1

print(simple_returns)
