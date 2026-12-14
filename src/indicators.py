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

    sma_df = df.assign(SMA=sma)

    return sma_df


def calculate_ema(df: pd.DataFrame, window:int) -> pd.DataFrame:

    # ema = df["Close"].ewm(span=window, adjust=False).mean()

    # ema_df = df.assign(EMA=ema)
    #
    # Used dictionary unpacking in second implementation
    ema_df = df.assign(**{
        f'EMA_{window}': df['Close'].ewm(span=window, adjust=False).mean()

    })

    return ema_df

def calculate_volatility(df: pd.DataFrame, window: int) -> pd.DataFrame:
    returns = df['Close'].pct_change()
    rolling_vol = returns.rolling(window=window).std()
    annualized_vol = rolling_vol * np.sqrt(252)
    vol_df = df.assign(**{
        f'Vol_{window}': annualized_vol


    })
    return vol_df

def calculate_rsi():
    ...



if __name__ == "__main__":
    #print(calculate_returns(dl.load_market_data()))
    #print(calculate_volatility(dl.load_market_data(), 20))
    print(calculate_ema(dl.load_market_data(), 20))
