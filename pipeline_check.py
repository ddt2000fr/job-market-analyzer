from transformers import pipeline

clf = pipeline("sentiment-analysis",
model="distilbert-base-uncased-finetuned-sst-2-english")
examples = ["We are searching for highly skilled web designers with experience working within corporate brand standards and guidelines.",
            "The ideal candidates would have advanced skills in creating wireframes, designing mobile applications, landing pages, interactive sites qa testing, experience working with various interfaces and familiarity with uxui design principles.",
            "You have strong project management skills setting up and adhering to detailed production timelines, following up with team members to get what you need and organizing creative assets for developers."]
for text in examples:
    result = clf(text, truncation=True)
    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f}){text[:80]}")