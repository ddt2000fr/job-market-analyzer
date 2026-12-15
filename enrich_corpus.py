import csv
from pathlib import Path
from transformers import pipeline
from load_corpus import ds

MODEL_NAME = "valhalla/distilbart-mnli-12-1"

CANDIDATE_LABELS = [
    "web development",
    "data science",
    "management",
    "marketing and business development",
    "finance and accounting",
    "law and justice",
    "sales, customer service, support",
    "medicine",
    "construction",
    "research"

]

# Initialize once at module level so your future web app can import classify_job_description
classifier = pipeline(
    "zero-shot-classification",
    model=MODEL_NAME,
)


def classify_job_description(
    text: str,
    candidate_labels: list[str] = CANDIDATE_LABELS,
    multi_label: bool = False,
) -> dict:
    """
    Classify a job description (or live user input) into candidate job categories.
    """
    if not text or not text.strip():
        return {"top_label": "unknown", "top_score": 0.0, "all_scores": {}}

    # Keep input within the model's context budget and speed up CPU inference
    cleaned_text = text.strip()[:2000]

    result = classifier(
        cleaned_text,
        candidate_labels=candidate_labels,
        hypothesis_template="This job posting is for a role in {}.",
        multi_label=multi_label,
    )

    scores_map = {
        label: round(float(score), 4)
        for label, score in zip(result["labels"], result["scores"])
    }

    return {
        "top_label": result["labels"][0],
        "top_score": round(float(result["scores"][0]), 4),
        "all_scores": scores_map,
    }


def enrich_sample(
    sample_size: int = 30,
    output_path: str = "results/enriched_sample2.csv",
) -> None:
    """Run zero-shot classification over a sample from load_corpus.ds and save to CSV."""
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    sample_rows = ds[:sample_size]
    enriched_rows = []

    for idx, row in enumerate(sample_rows, start=1):
        title = (row.get("position_title") or "").strip()
        company = (row.get("company_name") or "").strip()
        description = (row.get("job_description") or "").strip()

        combined_text = f"Position: {title}\n{description}" if title else description
        prediction = classify_job_description(combined_text)

        enriched_rows.append({
            "company_name": company,
            "position_title": title,
            "job_description": description,
            "predicted_category": prediction["top_label"],
            "confidence_score": prediction["top_score"]
        })
        print(
            f"[{idx}/{len(sample_rows)}] {title or 'Untitled'} -> "
            f"{prediction['top_label']} ({prediction['top_score']})"
        )

    fieldnames = [
        "company_name",
        "position_title",
        "job_description",
        "predicted_category",
        "confidence_score"
    ]

    with output_file.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched_rows)

    print(f"\nSaved {len(enriched_rows)} enriched rows to {output_file}")


if __name__ == "__main__":
    enrich_sample(sample_size=30)
