
from transformers import AutoModelForQuestionAnswering, AutoTokenizer, pipeline
import pickle

products = pickle.load(open("filement_descriptions.pickle", "rb"))

model_name = "deepset/roberta-base-squad2"
nlp = pipeline('question-answering', model=model_name, tokenizer=model_name)


for product in products:
    QA_input = {
        'question': 'What is the recomended bed temperature? If there is none then answer "None"',
        'context': product
    }
    res = nlp(QA_input)
    print(res)

