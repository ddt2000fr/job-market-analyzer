# Job Market Analyzer Chatbot
In this project, we aim to create a chatbot that selects job ads whose required skills match a user's uploaded CV.

## Corpus
See the full documentation in [DATASET_CARD.md](DATASET_CARD.md).
- **Source:** job-descriptions by jacob-hugging-face https://huggingface.co/datasets/jacob-hugging-face/job-descriptions
- **Size:** 853
- **Why:** This csv corpus contains four columns : `company_name`, `job_description`, `position_title`, `description_length`.
I decided to start with a rather small corpus with a very clear structure, because in case of potential errors it would be easier to analyze. Then I may reproduce the experiment on a bigger corpus. 
## Setup
- **Environment:** Python virtual environment (`.venv`) on macOS
- **Core Dependencies:** `scikit-learn`, `numpy`, `ollama`
You can run the main scripts in the command line, with :
`python load_corpus.py` 
`python baseline_search.py "your term"`
`python llm_check.py`

## Week 1 Progress

This week, I set up a virtual environment where I installed `scikit-learn`, `numpy` and `ollama`. I also chose the corpus for my project : I decided to start with a small corpus of 853 texts with the idea that I may extend it later, once I succeed with this one. While doing the exercices, I had a difficulty with sorting job ads in the `baseline_search` script. To be more exact, I didn't know how to sort them elegantly, but then I found `argsort()` function in the numpy module.

Otherwise, I didn't encounter any problems. As for LLMs, I already have experience querying models from the ollama family during my internship.

## Week 2 Progress

During the second week, I ran three pipelines on my corpus : tokenization test pipeline with distilbert-base-uncased (`tokenizer_check.py`), sentiment-analysis check pipeline (`pipeline_check.py`) and the main pipeline for zero-shot classification of job descriptions (`enrich_corpus.py`).

Zero-shot classification of job descriptions works rather well on my corpus when the job categories are well defined. At this stage, I defined 10 main categories: "web development," "data science," "management," "marketing and business development," "finance and accounting," "law and justice," "sales, customer service, support," "medicine," "construction," and "research."

The main challenge I encountered was that I initially did not know which NLP task to choose for my pipeline or which categories to set up. However, I eventually realized that I could use zero-shot classification at this stage with ten job categories.







