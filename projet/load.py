from joblib import load
from sklearn.feature_extraction.text import TfidfVectorizer

load_model = load("out/language_detection.pkl")

model = load_model["model"]
vector = load_model["vector"]

X_test = vector.transform([input("Text to detect: ")])
print(model.predict(X_test))
