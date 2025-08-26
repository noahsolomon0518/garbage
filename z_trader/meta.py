
from talib import *


class Patterns:
    breakaway = CDLBREAKAWAY
    two_crows = CDL2CROWS 
    three_black_crows = CDL3BLACKCROWS 
    three_inside_up_down = CDL3INSIDE
    three_line_strike = CDL3LINESTRIKE
    three_outside_up_down = CDL3OUTSIDE
    three_stars_in_south = CDL3STARSINSOUTH
    three_white_soldiers = CDL3WHITESOLDIERS
    abandoned_baby = CDLABANDONEDBABY
    advance_block = CDLADVANCEBLOCK
    belt_hold = CDLBELTHOLD
    breakaway = CDLBREAKAWAY
    closing_marubozu = CDLCLOSINGMARUBOZU
    concealing_baby_swallow = CDLCONCEALBABYSWALL
    counter_attack = CDLCOUNTERATTACK
    dark_cloud_cover = CDLDARKCLOUDCOVER
    doji = CDLDOJI
    doji_star = CDLDOJISTAR
    dragonfly_doji = CDLDRAGONFLYDOJI
    engulfing_pattern = CDLENGULFING
    evening_doji_star = CDLEVENINGDOJISTAR








ALL_PATTERNS = [value for key, value in Patterns.__dict__.items() if "__" not in key]




