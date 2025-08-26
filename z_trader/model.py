from multiprocessing import Pool
import yfinance as yf
from tqdm import tqdm
from functools import partial
from datetime import date, timedelta
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier
from stock_parser import *


end = date.today()
start =  end -  timedelta(days=7)
start = start.strftime("%Y-%m-%d")
end = end.strftime("%Y-%m-%d")

def download(stock_name):
    data =  yf.download(stock_name, start = start, end = end, progress = False, interval="1m", show_errors=False)
    data["stock_name"] = [stock_name for i in range(len(data.index))]
    return data


def load_data(dataset_path, overwrite = False):
    """ Uses multiprocessing to load many stock datasets at once. """
    if os.path.exists(dataset_path) and not overwrite:
        df = pd.read_csv(dataset_path)
    else:
        stock_names = list(pd.read_csv("data/bats_symbols.csv")["Name"])[:100]
        df = pd.concat([download(name) for name in tqdm(stock_names)])
        df.to_csv(dataset_path)
    return df


def train_model(x_train, y_train, x_test, y_test):
    model = XGBClassifier()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test, y_test)
    print(accuracy_score(y_test, predictions))
    return model


instructions = [
    dict(function = fn)
    for fn in ALL_PATTERNS
]

fn = make_parser(instructions)
DF = fn(load_data("data/df.csv"))
train_stocks, test_stocks = DF.stock_names[:20],  DF.stock_names[20:]

