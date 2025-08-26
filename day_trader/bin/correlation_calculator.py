""" Tools to calculate correlation between 2 or more stocks. """
import yfinance as yf
from pandas import DataFrame
import pandas as pd


def calculate_correlations(stocks, date):
    data = {}
    for stock in stocks:
        stock_data = yf.download(stock, date, interval="1m", progress=False)
        if(len(stock_data)!=0):
            data[stock] = stock_data["Close"]
            print(f"Loaded data for {stock}")
        else:
            print(f"No data for {stock}")
    print(data)
    df = DataFrame(data=data)
    print(df.corr())


if __name__ == "__main__":
    df = pd.read_csv("bats_symbols.csv")
    calculate_correlations(df["Name"][:10], '2022-11-14')
