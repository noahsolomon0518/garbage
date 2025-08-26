from model import DF
from meta import *
from stock_parser import *
from tqdm import tqdm

instructions = [
    dict(function = Patterns.engulfing_pattern)
]


def evaluate_longs(df, column_name, window_size = 60, profit_margin = 0.01, bailout_margin = 0.005, timeout = 300):
    indices = df[df[column_name] == 100].index
    print(indices)
    positives = 0
    for i in indices:
        # Calculate profitable longs
        start = df["Close"][i]
        for j in range(i, min(i + timeout, len(df.index) - 1)):
            if (df["Close"][j] - start) / start >= profit_margin:
                positives += 1
                break
            if (df["Close"][j] - start) / start <= -bailout_margin or  j == i + window_size - 1 + timeout:
                break
    print(f"{str(positives)}/{str(len(indices))}")

def evaluate_shorts(df, column_name, window_size = 60, profit_margin = 0.03, bailout_margin = 0.001, timeout = 300):
    indices = df[df[column_name] == -100].index
    positives = 0
    for i in indices:
        # Calculate profitable longs
        start = df["Close"][i]
        for j in range(i, min(i + timeout, len(df.index) - 1)):
            if (df["Close"][j] - start) / start <= -profit_margin:
                positives += 1
                break
            if (df["Close"][j] - start) / start >= bailout_margin or  j == i + window_size - 1 + timeout:
                break
    print(f"{str(positives)}/{str(len(indices))}")




if __name__ == "__main__":
    fn = make_parser(instructions)
    df = fn(DF)
    evaluate_longs(df, "CDLENGULFING_")
    evaluate_shorts(df, "CDLENGULFING_")