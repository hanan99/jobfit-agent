"""Create a small, reproducible sample of job postings from the public dataset.

Source: Hugging Face dataset nathansutton/data-science-job-descriptions (WTFPL).
"""

from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw/job-descriptions.jsonl")
OUT_PATH = Path("data/samples/jobs.jsonl")
N_SAMPLES = 50
SEED = 42
MIN_CHARS, MAX_CHARS = 500, 8000



def main() -> None:
    df = pd.read_json(RAW_PATH, lines=True)
    print(f"loaded:            {len(df)}")

    df = df.drop_duplicates(subset="job_description")
    print(f"after dedup:       {len(df)}")

    lengths = df["job_description"].str.len()
    df = df[lengths.between(MIN_CHARS, MAX_CHARS)]
    print(f"after length:      {len(df)}")

    # Remove email addresses (personal data of recruiters)
    df["job_description"] = df["job_description"].str.replace(
        r"\S+@\S+\.\S+", "[email]", regex=True
    )

    df = df.sample(n=N_SAMPLES, random_state=SEED).reset_index(drop=True)
    df.insert(0, "id", [f"job_{i:03d}" for i in range(1, N_SAMPLES + 1)])
    df = df.rename(columns={"job_description": "description"})
    df = df[["id", "title", "company", "description"]]

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_json(OUT_PATH, orient="records", lines=True, force_ascii=False)
    print(f"saved {len(df)} postings to {OUT_PATH}")


if __name__ == "__main__":
    main()