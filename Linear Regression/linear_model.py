import numpy as np
import pandas as pd
from numpy.linalg import inv
from numpy import matmul
import matplotlib.pyplot as plt

class LinearModel:
    def __init__(self):
        self.b = None
        self.x = None
        self.y = None



    def fit(self, x: np.array, y):
        self.b = matmul(matmul(inv(matmul(x.transpose(), x)), x.transpose()), y)
        self.x = x
        self.y = y
        self.fitted_y = matmul(x, self.b)

    def predict(self, x):
        return matmul(x, self.b)
    

    def residuals(self):
        return self.predict(self.x) - self.y






