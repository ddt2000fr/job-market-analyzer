# pip install ollama
import ollama
response = ollama.chat(
model="qwen2.5:1.5b",
messages=[{"role": "user", "content": "How many job descriptions in the corpus are related to Data Science?"}],)
print(response["message"]["content"])