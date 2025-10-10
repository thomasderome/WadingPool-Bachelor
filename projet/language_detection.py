from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib
import pandas as pd

dataset = pd.read_csv("data/dataset_lang_detection.csv")

tokenizer = TfidfVectorizer()

X = tokenizer.fit_transform(dataset["text"])
y = dataset["labels"]

model = MultinomialNB(alpha=1)
model.fit(X=X, y=y)

dataset_test = pd.read_csv("data/test_lang.csv")


#Testing phase and result 
result_fail = {}
result_sucess = {} 

#print(model.predict(tokenizer.transform([input('Text: ')])))

for label, text in zip(dataset_test["labels"], dataset_test["text"]):
    X_test = tokenizer.transform([text])
    predict = model.predict(X_test)[0]
    if not predict == label: 
        if result_fail.get(label): 
            result_fail[label] += 1
            
        else: result_fail[label] = 1

    else:
        if result_sucess.get(label): result_sucess[label] += 1
        else: result_sucess[label] = 1

print(result_sucess)
print(result_fail)

save_model = {
    "model": model,
    "vector": tokenizer
}

joblib.dump(save_model, "out/language_detection.pkl")