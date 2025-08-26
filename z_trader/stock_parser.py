from talipp.indicators import *
from model import DF
import numpy as np
import pandas as pd
from meta import *





def base_fn(df):
    return df

def parse_args(args):
    return "_".join([f"{key}={value}"for key, value in args.items()])

def pattern_wrapper(process_fn, child_fn, **kwargs):
    def wrapped(df):
        df = child_fn(df)
        print("Executing " + process_fn.__name__)
        column_name = process_fn.__name__ if kwargs else process_fn.__name__ + "_" + parse_args(kwargs)
        df[column_name] = np.zeros(len(df.index))
        stock_names = df["stock_name"].unique()
        values_by_stock = []
        for stock in stock_names:
            stock_values = df[df["stock_name"] == stock]
            values_by_stock.append(
                process_fn(stock_values["Open"], 
                stock_values["High"], 
                stock_values["Low"], 
                stock_values["Close"], 
                **kwargs)
            )
        df[column_name] = pd.concat(values_by_stock)
        return df
    return wrapped

def profitable_long_wrapper(child_fn, profit_margin = 0.01, bailout_margin = 0.001, timeout = 60):
    def wrapped(df):
        col_name = f"profitable_longs_prfmrg={str(profit_margin)}_bltmrg={str(bailout_margin)}_to={str(timeout)}"
        df[col_name] = np.zeros(len(df.index))
        for _, group in df.groupby("stock_name"):
            for i in range(group.index[0], group.index[-1] + 1 - 60):
                # Calculate profitable longs
                start = df["Close"][i]
                for j in range(i, min(i + timeout, len(df.index) - 1)):
                    if (df["Close"][j] - start) / start >= profit_margin:
                        df[col_name][i] = 1
                        break
                    if (df["Close"][j] - start) / start <= -bailout_margin or  j == i + timeout - 1:
                        df[col_name][i] = 0
        return df


def sma_wrapper(fn, period = 60, column = "Close"):
    def sma(df):
        df = fn(df)
        col_name = f"sma_{column}_{str(period)}"
        df[col_name] = np.zeros(len(df.index))
        stock_names = df["stock_name"].unique()
        smas = []
        for stock in stock_names:
            stock_values = df[df["stock_name"] == stock][column]
            if(len(stock_values) <= period):
                smas.extend([0 for i in range(len(stock_values))])
                continue
            sma = [0 for i in range(period-1)] + list(SMA(period, stock_values))
            smas.extend(sma)
        df[col_name] = smas
        return df

    return sma







instructions = [
    dict(function = fn)
    for fn in ALL_PATTERNS
]

def make_parser(instructions: list[dict]):
    fn = base_fn
    for instruction in instructions:
        process_fn = instruction.pop("function")
        fn = pattern_wrapper(process_fn, fn, **instruction)
    return fn


if __name__ == "__main__":
    fn = make_parser(instructions)
    df = fn(DF)
    for col_name in df.columns[8:]:
        print(df[col_name].value_counts())

# import matplotlib.pyplot as plt
# df = df[(df.stock_name == "UVXY") & (df.sma_Close_10 != 0) & (df.sma_Close_50 != 0)]

# plt.plot(df["sma_Close_10"])
# plt.plot(df["sma_Close_50"])
# plt.plot(df["Close"])
# plt.show()