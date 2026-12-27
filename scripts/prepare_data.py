"""Build the retrieval dataset files from the SQuAD validation split.

Run from the project root:
    python -m scripts.prepare_data
"""

import logging
from pathlib import Path
from statistics import mean

from src.data import build_corpus, build_questions, load_squad, save_jsonl

DATA_DIR = Path("data/processed")
N_QUESTIONS = 500
SEED = 42

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)
logging.getLogger("httpx").setLevel(logging.WARNING)


def main() -> None:
    dataset = load_squad("validation")
    corpus, context_to_pid = build_corpus(dataset)
    questions = build_questions(dataset, context_to_pid, n=N_QUESTIONS, seed=SEED)

    save_jsonl(corpus, DATA_DIR / "corpus.jsonl")
    save_jsonl(questions, DATA_DIR / "questions_original.jsonl")

    avg_words = mean(len(p["text"].split()) for p in corpus)
    logger.info("Questions in split:        %d", len(dataset))
    logger.info("Unique passages (corpus):  %d", len(corpus))
    logger.info("Avg passage length:        %.1f words", avg_words)
    logger.info("Avg questions per passage: %.2f", len(dataset) / len(corpus))
    logger.info("Sampled questions:         %d", len(questions))
    logger.info("Saved files to %s", DATA_DIR)


if __name__ == "__main__":
    main()
