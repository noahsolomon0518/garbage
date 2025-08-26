from backtesting.test import GOOG
from backtesting import Strategy
from backtesting.lib import crossover
from talib import MA
from backtesting import Backtest
from model import download

df = download("AAPL")

class SMAStrategy(Strategy):
    n1 = 10
    n2 = 20

    def init(self):
        self.sma1 = self.I(MA, self.data.Close, self.n1)
        self.sma2 = self.I(MA, self.data.Close, self.n2)
    

    def next(self):
        # If sma1 crosses above sma2, close any existing
        # short trades, and buy the asset
        if crossover(self.sma1, self.sma2):
            self.position.close()
            self.buy()

        # Else, if sma1 crosses below sma2, close any existing
        # long trades, and sell the asset
        elif crossover(self.sma2, self.sma1):
            self.position.close()
            self.sell()

bt = Backtest(df, SMAStrategy, cash = 10000, commission = 0.002)
stats = bt.optimize(n1=range(5, 30, 5),
                    n2=range(10, 70, 5),
                    maximize='Equity Final [$]',
                    constraint=lambda param: param.n1 < param.n2)
print(stats)