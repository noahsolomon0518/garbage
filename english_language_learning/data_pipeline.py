""" Classes for different data engineering processes """
from typing import Tuple
import numpy as np
import pandas as pd
from iterstrat.ml_stratifiers import MultilabelStratifiedKFold
from sklearn.feature_extraction.text import CountVectorizer



""" Abstract class for all data engineering pipelines. """
class Pipeline:
    def __init__(self, filename, ):
        self.filename = filename
        self.df = pd.read_csv(filename)
        self.ids = self.df["text_id"].to_numpy()
        self.x, self.y = self._parse(self.df["full_text"], self.df.loc[:,"cohesion":])
        

        if(type(self.x) == pd.DataFrame or type(self.x) == pd.Series):
            self.x = self.x.to_numpy()

        if(type(self.y) == pd.DataFrame or type(self.y) == pd.Series):
            self.y = self.y.to_numpy()

        for dataset in (self.x, self.y):
            if(type(dataset) != np.ndarray):
                raise AssertionError(f"Datasets being returned from _parse function is of type {type(dataset)} not np.array or pd.DataFrame or pd.Series")

    """ Splits the data into k train-test combinations for evaluating. """
    def get_k_splits(self, k):
        splitter = MultilabelStratifiedKFold(n_splits=k, shuffle = True)
        for train_inds, test_inds in splitter.split(self.x, self.y):
            yield self.x[train_inds], self.y[train_inds], self.x[test_inds], self.y[test_inds]

    """ Returns the ids and processed x/y data"""
    def get_processed(self):
        return (self.ids, self.x, self.y)

    """ Abstract function that should be implemented in child classes. 
        This is where data is parsed and returned as [<x data>, <y data>] arrays. """
    def _parse(self, x, y) -> Tuple[np.ndarray, np.ndarray]:
        pass


""" Counts number of occurences per word. """
class WordCountPL(Pipeline):
    def __init__(self, filename, max_words = 100):
        self.max_words = max_words
        super().__init__(filename)



    def _parse(self, x, y) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        vectorizer = CountVectorizer()
        x = vectorizer.fit_transform(x).toarray()
        x = x.transpose()
        x = list(x)
        x.sort(key = lambda col: sum(col), reverse = True)
        x = np.array(x)
        x = x.transpose()
        return (x[:,:self.max_words], y)





   


if __name__ == "__main__":
    pl = WordCountPL("data/train.csv")


    for trainx, trainy, testx, testy in pl.get_k_splits(5):
        print(trainx.shape)