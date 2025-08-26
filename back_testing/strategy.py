import pandas as pd
import pandas_ta as ta
from talib import MA, OBV, LINEARREG_ANGLE
from indicators import NORMALIZED_LINREG_ANGLE, NORMALIZED_OBV_ANGLE, LOWS_AND_HIGHS
from backtesting import Strategy
from backtesting.lib import crossover
from backtesting.lib import crossover


class OBVDivergence(Strategy):
    """
    If period of time is trending one way but the OBV is trending the other thats a signal for 
    a trend reversal.
    """

    b_period = 5
    angle_difference = 5
    OPTIMIZE_PARAMS = {
        "b_period": range(5, 40, 5),
        "angle_difference": [0.5, 1, 2, 3, 4, 5, 6, 7]
    }


    def init(self):
        self.b_angle = self.I(NORMALIZED_LINREG_ANGLE, self.data.Close, self.b_period)
        self.obv_angle = self.I(NORMALIZED_OBV_ANGLE, self.data.Close, self.data.Volume, self.b_period)

    def next(self):
        # If trending up but buy volume decreasing sell
        # if(self.b_angle[-1] > 0 and self.obv_angle[-1] < 0):
        #     self.sell()

        if(self.b_angle[-1] < -0.5 and self.obv_angle[-1] > 0):
            self.buy(sl = self.data.Close - self.data.Close * 0.01, tp = self.data.Close + self.data.Close * 0.02)




class ConsolidationBreakout(Strategy):
    def init(self):
        self.lows_and_highs = self.I(LOWS_AND_HIGHS, self.data.Close)
        self.close = self.I(lambda: self.data.Close)
    def next(self):

        pass


