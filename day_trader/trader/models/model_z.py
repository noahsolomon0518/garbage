import xgboost as xgb
from multiprocessing import Pool
import yfinance as yf
from tqdm import tqdm
from functools import partial
from datetime import date, timedelta
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

end = date.today()
start =  end -  timedelta(days=7)
start = start.strftime("%Y-%m-%d")
end = end.strftime("%Y-%m-%d")


def download(stock_name):
    
    data =  yf.download(stock_name, start = start, end = end, progress = False, interval="1m", show_errors=False)
    data["stock_name"] = [stock_name for i in range(len(data.index))]
    return data

def find_uncorrelated_stocks():
    if not os.path.exists("stock_correlation.csv"):
        stock_names = list(pd.read_csv("bats_symbols.csv")["Name"])[:100]
        data = {}
        for stock in stock_names:
            stock_data = yf.download(stock, start, end, interval="1m", progress=False)
            if(len(stock_data)!=0):
                data[stock] = stock_data["Close"]
                print(f"Loaded data for {stock}")
            else:
                print(f"No data for {stock}")
        df = pd.DataFrame(data=data)
        corr = df.corr()
        corr.to_csv("stock_correlation.csv")
    else:
        corr = pd.read_csv("stock_correlation.csv", index_col=0)
    stock_names = [[col_name for col_name in corr.columns if abs(corr.loc[index, col_name]) < 0.60] for index in corr.columns]
    max_len = max([len(i) for i in stock_names])
    stock_names = [i for i in stock_names if len(i) == max_len][0]
    df = pd.concat([download(name) for name in tqdm(stock_names)])
    df.to_csv("uncorrelated_stocks.csv")
    return df

def load_data(dataset_path, overwrite = False):
    """ Uses multiprocessing to load many stock datasets at once. """
    if os.path.exists(dataset_path) and not overwrite:
        df = pd.read_csv(dataset_path)
    else:
        stock_names = list(pd.read_csv("bats_symbols.csv")["Name"])[:100]
        data = {}
        for stock in tqdm(stock_names):
            stock_data = yf.download(stock, start, end, interval="1m", progress=False)
            if(len(stock_data)!=0):
                data[stock] = stock_data["Close"]
            else:
                print(f"No data for {stock}")
        df = pd.DataFrame(data=data)
        corr = df.corr()

        stock_names = [col_name for col_name in corr.columns if abs(corr.loc["UVXY", col_name]) < 0.80]
        df = pd.concat([download(name) for name in tqdm(stock_names)])
        df.to_csv(dataset_path)
    return df


def vectorize_data(df, window_size = 60, profit_margin = 0.01, bailout_margin = 0.005, timeout = 60):
    data = dict(
        stock = [],
        avg = [],
        std = [],
        z = [],
        profit = []
    )
    for name, group in tqdm(df.groupby("stock_name")):
        for i in range(0, len(group) - window_size - timeout, 5):
            
            horizon = df.iloc[i:i+window_size,:]
            start = df.iloc[i+window_size-1]["Close"]
            mean = horizon["Close"].mean()
            std = horizon["Close"].std()
            z = (start - mean) / std
            data["avg"].append(mean)
            data["std"].append(std)
            data["z"].append(z)
            data["stock"].append(name)
            for j in range(i+window_size, i+window_size + timeout):
                if (df["Close"][j] - start) / start >= profit_margin:
                    data["profit"].append(True)
                    break
                if (df["Close"][j] - start) / start <= -bailout_margin or  j == i + window_size - 1 + timeout:
                    data["profit"].append(False)
                    break
    df = pd.DataFrame(data, columns=data.keys())
    return df





import random
import numpy as np
def train_model(df, test_size = 0.5):
    stocks = list(df["stock"].unique())
    random.shuffle(stocks)

    test_stocks = stocks[:int(len(stocks)*test_size)]
    train_stocks = stocks[int(len(stocks)*test_size):]
    train_set = df[df["stock"].isin(train_stocks)]
    test_set = df[df["stock"].isin(test_stocks)]
    x_train = np.array(train_set.loc[:,["z"]])
    y_train = np.array(train_set["profit"])
    x_test = np.array(test_set[test_set["profit"] == 1].loc[:,["z"]])
    y_test = np.array(test_set[test_set["profit"] == 1]["profit"])

    classifier = xgb.XGBClassifier(max_depth = 5)
    classifier.fit(x_train, y_train)


    preds = classifier.predict(x_test)
    print(accuracy_score(y_test, preds))
    # plt.plot(classifier.predict(np.linspace(-3,3, 100)))
    # plt.show()
    return classifier


from xgboost import plot_tree



import matplotlib.pyplot as plt

if __name__ == "__main__":
    find_uncorrelated_stocks()

    # df = load_data("partial_data.csv", True)
    # data = vectorize_data(df)
    # model = train_model(data)
    # plot_tree(model)
    # plt.show()

    #data = clean_data("AAPL")
    #predictions = model.predict(data.iloc[:, ["avg", "std", "z"]])



    # pos_ind = [i+60 for i in range(len(predictions)) if predictions[i] == 1]
    # neg_ind = [i+60 for i in range(len(predictions)) if predictions[i] == 0]
    # d = list(yf.download("AAPL", start, end, interval="1m", progress=False)["Close"])
    # plt.plot(d)
    # plt.scatter([(pos, d[pos]) for pos in pos_ind])
    # plt.scatter([(neg, d[neg]) for neg in neg_ind])
    # plt.show()





    # df = data[data["z"] <= -2.5]
    # print(len(df[df["profit"] == 1].index)/len(df.index))
    # print(len(df.index))
    # plt.scatter(data["z"], data["profit"])
    # plt.show()
    # print(data.corr())