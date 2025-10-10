import csv, json

with open("data/trust_review_scrap.json", 'r') as data:
    dataset = json.load(data)
    data.close()

rows = []
for texte in dataset['pos']:
    rows.append({'text': texte, 'label': 'pos'})

for texte in dataset['neg']:
    rows.append({'text': texte, 'label': 'neg'})

with open("data/csv_review_trust.csv", "w") as f:
    writer = csv.DictWriter(
        f,
        ['text', 'label']
    )
    
    writer.writeheader()
    writer.writerows(rows)
    f.close()
