# Week 2 — Pretrained Models

## Step 1 - Subword Tokenization

A. Only the fllowing words got split into smaller pieces in my sentences: "frame-s", "q-a-testing", "u-x-ui", "ad-hering" and "timeline-s", because these are rare domain-specific terms or just rare grammatical forms of certain verbs and nouns.
B. The number of tokens is higher than the number of words because rare words are split into several tokens.
C. There are always two more `token_ids` than there are tokens, because we also count token ids of the hidden tokens for the begginning of the phrase and for the ending.

## Step 2 - Test your first pipeline

 We should include `truncation` parameter when feeding full job descriptions into a Transformer model like DistilBERT because texts in the corpus have varying lengths and many exceed the model's maximum input limit of tokens. However, we should also be mindful that truncation=True discards the end of long job ads, which may contain important skill requirements, so chunking or summarizing long descriptions may be better later.

 ## Step 3 - Enrich your corpus

One error that caught my attention in my test set of 30 job descriptions is that the model classified a few postings titled "Web Developer" under the "marketing and business development" category. This likely happened because the word "marketing" appeared several times in those descriptions, confusing the model.

Otherwise, categories such as "management," "marketing and business development," and "software development" were attributed correctly to most of the job descriptions.

I replaced the category "Software Development" with "Web Development" and observed that jobs titled "Web Developer" and "Web Designer" are now assigned to the right category - "Web Development", instead of "marketing".

 ## Step 4 - Read the model card

 ### valhalla/distilbart-mnli-12-1
 
1. This model was uploaded by Suraj Patil (valhalla username) and it is based on bart-large-mnli.
2. The model was fine-tuned on the Multi-Genre Natural Language Inference (MultiNLI) dataset. This dataset differs from my corpus because it consists of sentence pairs (a premise and a hypothesis) labeled for textual entailment, whereas my corpus consists of lengthy job postings.
3. This model is under MIT Licence and it is allowed for commercial use.
4. The limitations of this model are not mentioned by its authors.