import csv

with open("training_data.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    ds = [
        row for row in reader
        if row.get("job_description") and row["job_description"].strip()
    ]

documents = [row["job_description"] for row in ds]

token_counts = [len(doc.split()) for doc in documents]
num_docs = len(documents)
total_tokens = sum(token_counts)
avg_tokens = round(total_tokens / num_docs) if num_docs > 0 else 0

print(f"Loaded {num_docs} documents")
print(f"{num_docs} documents, {total_tokens} tokens, {avg_tokens} tokens/doc on average")