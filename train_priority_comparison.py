import re
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


RANDOM_STATE = 42
DATA_FILE = "train_complaint_dataset.csv"


def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#", " ", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def sentiment_to_priority(sentiment_value: int) -> str:
    """
    Default grouping for 8 sentiment labels (0..7):
    0-2 -> High, 3-5 -> Medium, 6-7 -> Low
    Adjust this mapping if your project uses a different definition.
    """
    if sentiment_value <= 2:
        return "High"
    if sentiment_value <= 5:
        return "Medium"
    return "Low"


def prepare_data(csv_path: Path):
    df = None
    for enc in ("utf-8", "latin-1", "cp1252"):
        try:
            df = pd.read_csv(csv_path, encoding=enc)
            break
        except UnicodeDecodeError:
            continue
    if df is None:
        raise UnicodeDecodeError(
            "read_csv",
            b"",
            0,
            1,
            "Could not decode CSV with utf-8, latin-1, or cp1252.",
        )
    required_cols = {"Sentiment", "SentimentText"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df.dropna(subset=["SentimentText", "Sentiment"]).copy()
    df["Sentiment"] = pd.to_numeric(df["Sentiment"], errors="coerce")
    df = df.dropna(subset=["Sentiment"]).copy()
    df["Sentiment"] = df["Sentiment"].astype(int)
    df["clean_text"] = df["SentimentText"].astype(str).apply(clean_text)
    df = df[df["clean_text"].str.len() > 0].copy()
    df["Priority"] = df["Sentiment"].apply(sentiment_to_priority)
    return df


def evaluate_model(model_name: str, pipeline: Pipeline, x_train, x_test, y_train, y_test):
    pipeline.fit(x_train, y_train)
    pred = pipeline.predict(x_test)

    labels = ["High", "Medium", "Low"]
    p, r, f, _ = precision_recall_fscore_support(
        y_test,
        pred,
        labels=labels,
        average=None,
        zero_division=0,
    )

    rows = []
    for label, pi, ri, fi in zip(labels, p, r, f):
        rows.append(
            {
                "Model": model_name,
                "Priority Class": label,
                "Precision": round(float(pi), 2),
                "Recall": round(float(ri), 2),
                "F1-score": round(float(fi), 2),
            }
        )

    p_avg, r_avg, f_avg, _ = precision_recall_fscore_support(
        y_test,
        pred,
        average="macro",
        zero_division=0,
    )
    rows.append(
        {
            "Model": model_name,
            "Priority Class": "Average",
            "Precision": round(float(p_avg), 2),
            "Recall": round(float(r_avg), 2),
            "F1-score": round(float(f_avg), 2),
        }
    )
    return rows


def main():
    script_dir = Path(__file__).resolve().parent
    csv_path = script_dir / DATA_FILE

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Could not find '{DATA_FILE}' in {script_dir}. "
            "Place the CSV in the same folder as this script."
        )

    df = prepare_data(csv_path)
    x = df["clean_text"]
    y = df["Priority"]

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    models = [
        (
            "TFIDF + LogisticRegression",
            Pipeline(
                [
                    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2)),
                    ("clf", LogisticRegression(max_iter=2000, random_state=RANDOM_STATE)),
                ]
            ),
        ),
        (
            "TFIDF + LinearSVC",
            Pipeline(
                [
                    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2)),
                    ("clf", LinearSVC()),
                ]
            ),
        ),
        (
            "TFIDF + MultinomialNB",
            Pipeline(
                [
                    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2)),
                    ("clf", MultinomialNB()),
                ]
            ),
        ),
    ]

    all_rows = []
    for model_name, model in models:
        all_rows.extend(evaluate_model(model_name, model, x_train, x_test, y_train, y_test))

    results_df = pd.DataFrame(all_rows)
    print("\nTable: Priority Classification Performance Comparison\n")
    print(results_df.to_string(index=False))

    out_file = script_dir / "priority_classification_comparison.csv"
    results_df.to_csv(out_file, index=False)
    print(f"\nSaved table CSV to: {out_file}")


if __name__ == "__main__":
    main()
