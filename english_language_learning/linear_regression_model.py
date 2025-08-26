from statistics import mean
from sklearn.linear_model import LinearRegression
from sklearn.multioutput import MultiOutputRegressor
from data_pipeline import WordCountPL



def train_multi_output_linear_regressor(num_words):
    model = MultiOutputRegressor(LinearRegression())
    pl = WordCountPL("data/train.csv", num_words)
    accuracies = []
    counter = 1
    for train_x, train_y, test_x, test_y in pl.get_k_splits(10):
        model.fit(train_x, train_y)
        accuracy = model.score(test_x, test_y)
        print(f"Model {counter} score: {accuracy}")
        counter += 1
        accuracies.append(accuracy)
    print("Average Score:", str(mean(accuracies)))


for i in range(200, 300, 10):
    print(i)
    print()
    train_multi_output_linear_regressor(i)



        







