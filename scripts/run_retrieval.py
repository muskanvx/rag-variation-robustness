"""Evaluate a retriever on one version of the questions.

Usage (from the project root):
    python -m scripts.run_retrieval --retriever bm25 --variant original
"""

import argparse
import json
import logging
from pathlib import Path

from src.data import load_jsonl
from src.metrics import mrr, recall_at_k
from src.retrieval import BM25Retriever

DATA_DIR = Path("data/processed")
RESULTS_DIR = Path("results")
TOP_K = 10
RECALL_KS = (1, 5, 10)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


def build_retriever(name: str, corpus: list[dict[str, str]]):
    """Create the retriever with the given name."""
    if name == "bm25":
        return BM25Retriever(corpus)
    raise ValueError(f"Unknown retriever: {name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate passage retrieval.")
    parser.add_argument("--retriever", choices=["bm25"], default="bm25")
    parser.add_argument("--variant", default="original",
                        help="Which question file to use, e.g. original or uk.")
    args = parser.parse_args()

    corpus = load_jsonl(DATA_DIR / "corpus.jsonl")
    questions = load_jsonl(DATA_DIR / f"questions_{args.variant}.jsonl")
    retriever = build_retriever(args.retriever, corpus)

    retrieved = [retriever.search(q["question"], k=TOP_K) for q in questions]
    gold = [q["gold_pid"] for q in questions]

    results = {"retriever": args.retriever, "variant": args.variant,
               "n_questions": len(questions)}
    for k in RECALL_KS:
        results[f"recall@{k}"] = round(recall_at_k(retrieved, gold, k), 4)
    results[f"mrr@{TOP_K}"] = round(mrr(retrieved, gold), 4)

    for name, value in results.items():
        logger.info("%-12s %s", name, value)

    RESULTS_DIR.mkdir(exist_ok=True)
    out_path = RESULTS_DIR / f"{args.retriever}_{args.variant}.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    logger.info("Saved results to %s", out_path)


if __name__ == "__main__":
    main()