# Dataset Card: job-descriptions by jacob-hugging-face
## Description
The dataset consists of publicly available job descriptions from the US job market.

Unfortunately, the dataset card on Hugging Face is empty, so we cannot determine the exact year of these postings. However, since the dataset itself was uploaded in 2023, the postings likely date from that year or slightly earlier.
## Source & Licensing
[Original source (link)](https://huggingface.co/datasets/jacob-hugging-face/job-descriptions), Llama 2 Community License Agreement license. This licence allows commercial and educational use of materials.
## Structure
This csv corpus contains five columns : `company_name`, `job_description`, `position_title`, `description_length` and `model_response`, but we only use the first four columns. The content of these columns is rather obvious from their names. We use `job_description` as
`documents`.
## Size & Statistics
- **Documents:** 853
- **Tokens:** 410 904
- **Average Number of Tokens per Doc:** 482.
## Collection & Processing
It is unknown how the original data was collected, but personnally I deleted the last column (`model_response`) since we don't use it.
Then as a result of lab 2, I enriched the corpus with two columns : `predicted_category` (job category) and `confidence_score`.
## Limitations & Biases
This data is not noisy and it is rather well-structured, so I didn't get many problems doing zero-shot classification of texts.
This corpus is not well-adapted for the sentiment-analysis task, as all descriptions get classified as "positive".