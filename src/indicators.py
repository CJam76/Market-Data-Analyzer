import pandas as pd
import data_loader as dl
import numpy as np


def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:

    pt = df['Close']      # specified days closing price
    pt_1 = df['Close'].shift(1)    # previous closing price


    returns_df = df.assign(daily_returns=(pt / pt_1) - 1)

    return returns_df

def calculate_log_returns(df: pd.DataFrame) -> pd.DataFrame:

    pt = df['Close']
    pt_1 = df['Close'].shift(1)



    log_returns_df = df.assign(log_returns = np.log(pt / pt_1))

    return log_returns_df

def calculate_sma(df: pd.DataFrame, window: int) -> pd.DataFrame:

    sma = df["Close"].rolling(window=window).mean()

    sma_df = df.assign(sma=sma)

    return sma_df


def calculate_ema(df: pd.DataFrame, window:int) -> pd.DataFrame:

    ...

def calculate_volatility():
    ...

def calculate_rsi():
    ...



if __name__ == "__main__":
    #print(calculate_returns(dl.load_market_data()))
    print(calculate_sma(dl.load_market_data(), 5))
