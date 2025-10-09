from os.path import exists
import pandas as pd
import re, csv

row = []

def text_cleaner(text: str) -> str:
    text = re.sub(r"[^\w\s]", '', text) # remove ponctuation
    text = re.sub(r"\s+", ' ', text) # remove multiple space
    return text.lower().replace('\n', '').replace('\t', '') # to lower case, replace enter ect ..

dataset_traiement = pd.read_csv("data/dataset_lang_detection.csv")

for index in dataset_traiement["text"]:
    print(index)

#if not exists('data/dataset.csv'): open_method = "a"
#else: open_method = "w"
#
#with open("data/dataset.csv", open_method) as dataset_file:
#    writer = csv.DictWriter(f=dataset_file, fieldnames=['label', 'review'])
#    writer.writeheader()
#    writer.writerows(row)
#    dataset_file.close()
