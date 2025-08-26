from linear_model import LinearModel
import pandas as pd



def question_1():
    model = LinearModel()
    dataset = pd.read_csv("data.csv")
    x = dataset.iloc[:,1:].to_numpy()
    y = dataset.iloc[:, 0].to_numpy()
    model.fit(x, y)
    residuals = model.residuals()
    print(residuals)





if __name__ == "__main__":
    question_1()



