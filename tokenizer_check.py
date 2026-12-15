from transformers import AutoTokenizer

MODEL_NAME = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

corpus_sentences = [
    "We are searching for highly skilled web designers with experience working within corporate brand standards and guidelines.",
    "The ideal candidates would have advanced skills in creating wireframes, designing mobile applications, landing pages, interactive sites qa testing, experience working with various interfaces and familiarity with uxui design principles.",
    "You have strong project management skills setting up and adhering to detailed production timelines, following up with team members to get what you need and organizing creative assets for developers."
]
for sentence in corpus_sentences:
    word_count = len(sentence.split())
    tokens = tokenizer.tokenize(sentence)
    token_ids = tokenizer.encode(sentence)

    print(f"'{sentence}'")
    print(f"{word_count} words -> {len(tokens)} tokens: {tokens}")
    print(f"ids: {token_ids}")
    print()

print(f"Vocabulary size: {tokenizer.vocab_size}")