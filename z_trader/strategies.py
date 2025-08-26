from backtesting import Strategy
from talib import CDLENGULFING



class EngulfingStrategy(Strategy):
    profit_margin = 0.01
    bailout_margin = 0.001

    def init(self):
        self.engulfing = self.I(CDLENGULFING, self.data.Open, self.data.High, self.data.Low, self.data.Close)

    

    def next(self):