import pandas as pd
import data_loader as dl
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

def calculate_returns():
    df = dl.load_market_data()
    pt = df['Close']      # specified days closing price
    pt_1 = df['Close'].shift(1)    # yesterday's closing price


    returns_df = df.assign(daily_returns=(pt / pt_1) - 1)

    return(returns_df)

def calculate_log_returns():
    df = dl.load_market_data()
    pt = df['Close']
    pt_1 = df['Close'].shift(1)



    log_returns_df = df.assign(log_returns = np.log(pt / pt_1))

    return(log_returns_df)

def calculate_sma():
    ...

def calculate_ema():
    ...

def calculate_volatility():
    ...

def calculate_rsi():
    ...

print(calculate_log_returns())
