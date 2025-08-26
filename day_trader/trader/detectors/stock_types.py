""" Common types of features that occur in day trading """
import enum
from dataclasses import dataclass


class Direction(enum.Enum):
    POSITIVE = 1
    NEGATIVE = -1

class WaveClassification(enum.Enum):
    PEAK = 0
    VALLEY = 1

class LowOrHighClassification(enum.Enum):
    START = 0
    LOWER_LOW = 1
    LOWER_HIGH = 2
    HIGHER_LOW = 3
    HIGHER_HIGH = 4


@dataclass
class Point:
    x: float
    y: float

    @property
    def point(self):
        return (self.x, self.y)


class High(Point):
    def __init__(self, x: int, y: float):
        super().__init__(x, y)

    def compute_classification(self, last_high = None):
        """ Way to calculate the classification of the `LowOrHigh` """
        if last_high == None: return LowOrHighClassification.START
        return LowOrHighClassification.HIGHER_HIGH if self.y > last_high else LowOrHighClassification.LOWER_HIGH


class Low(Point):
    def __init__(self, x: int, y: float):
        super().__init__(x, y)

    def compute_classification(self, last_low = None):
        """ Way to calculate the classification of the `LowOrHigh` """
        if last_low == None: return LowOrHighClassification.START
        return LowOrHighClassification.HIGHER_LOW if self.y > last_low else LowOrHighClassification.LOWER_LOW





@dataclass
class Wave:
    """ Datatype to represent a wave feature in a portfolio. Automatically calculates properties of the wave based
        on left, center, and right cordinates. """

    left: tuple
    right: tuple
    center: tuple
    length: float
    pct_slant: float
    direction: int
    classification: WaveClassification

    def __init__(self, left: Point, center: Point, right: Point):
        self.left = left
        self.right = right
        self.center = center
        self.length = self._get_length()
        self.pct_slant = self._get_pct_slant()
        self.direction = self._get_direction()
        self.classification = self._get_classification()

    def _get_length(self) -> float:
        """ Total length of wave. """
        return self.right.x - self.left.x

    def _get_pct_slant(self) -> float:
        """ Percent increase in stock price between left and right. """
        return (self.right.y - self.left.y)/self.left.y

    def _get_direction(self) -> int:
        """ Gets the direction that the wave is going. """
        return Direction.POSITIVE if (self.right.y - self.left.y) >= 0 else Direction.NEGATIVE

    def _get_classification(self):
        return WaveClassification.PEAK if (self.center.y - self.left.y) > 0 else WaveClassification.VALLEY

@dataclass
class Breakout:
    """ Datatype to represent a sudden large increase or decrease in stock price. """

    points: list[Point]
    direction: int
    pct_change: float

    def __init__(self, points: list[Point]):
        self.points = points
        self.start = points[0]
        self.end = points[-1]
        self.direction = self._get_direction()
        self.pct_change = self._get_pct_change()

    def _get_direction(self) -> Direction:
        """ Direction the stock price goes in. Is a `Direction`. """
        return Direction.POSITIVE if (self.end.y - self.start.y) > 0 else Direction.NEGATIVE

    def _get_pct_change(self) -> float:
        """ Percent difference in initial stock price vs end stock price. """
        return (self.end.y - self.start.y)/self.start.y


    

class HeadAndShoulder:
    pass


