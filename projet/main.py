from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pandas, joblib, re, json

class Model():
    def __init__(self):
        learn_load = input('learn = 1, load = 2: ')
        if learn_load == "1":
            dataset = input("Enter name of you'r dataset: ")
            self.load_dataset(dataset)
            self.tokenizer = TfidfVectorizer()

            self.learning()

        elif learn_load == "2":
            model_load = input("Model name: ")
            self.load_country_code()
            self.load(model_load)
            self.chat()

    def chat(self):
        while True:
            response = input("Text: ")

            if response == "exit": break
            else:
                response = self.text_clean(response)
                token = self.vector.transform([response])
                predict = self.model.predict(token)

                print("")
                if predict[0] == "pos": print("Cet avis est positif")
                elif predict[0] == "neg": print("Cet avis est négatif")
                else:
                    print(predict[0])

                print("")

    def load(self, name: str) -> None:
        load = joblib.load(f"out/{name}.pkl")
        self.model, self.vector = load["model"], load["vector"]

    def load_dataset(self, dataset: str):
        self.dataset = pandas.read_csv(f"data/{dataset}")
        self.labels = self.dataset.head()

    def load_country_code(self):
        with open("data/CountryCodes.json", 'r') as f:
            self.cc = json.load(f)
            f.close()

    def clean_dataset(self):
        text = self.dataset['text']
        text = text.str.lower() # to lower case the text
        text = text.str.replace(r"[^\w\s]", '', regex=True) # remove ponctuation
        text = text.str.replace(r"\s+", ' ', regex=True) # remove multiple space
        text = text.str.replace(r'[\n\t]+', ' ', regex=True) # remove enter 
        text = text.str.strip() # remove space start text
        
        self.dataset["text"] = text

    def text_clean(self, text) -> str:
        text = text.lower()
        text = re.sub(r"[^\w\s]", '', text)
        text = re.sub(r"\s+", ' ', text)
        text = re.sub(r'[\n\t]+', '', text)
        text = text.strip()
        return text
    
    def learning(self) -> str:
        self.clean_dataset()

        X = self.tokenizer.fit_transform(self.dataset["text"])
        y = self.dataset["label"]

        self.model = MultinomialNB(alpha=1)
        self.model.fit(X=X, y=y)

        self.save_model()

    def save_model(self):
        name = input("Name of you'r model: ")

        save_model = {
            "model": self.model,
            "vector": self.tokenizer
        }
        
        joblib.dump(save_model, f"out/{name}.pkl")

Model()