"""Create the British English version of the question set.

Run from the project root:
    python -m scripts.make_variants
"""

import logging
from collections import Counter
from pathlib import Path

from src.data import load_jsonl, save_jsonl
from src.variation import to_uk_english

DATA_DIR = Path("data/processed")

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    questions = load_jsonl(DATA_DIR / "questions_original.jsonl")

    uk_questions = []
    replaced_words: Counter[str] = Counter()
    for q in questions:
        uk_text, changes = to_uk_english(q["question"])
        uk_questions.append(
            {**q, "question": uk_text, "original_question": q["question"], "changes": changes}
        )
        replaced_words.update(changes)

    save_jsonl(uk_questions, DATA_DIR / "questions_uk.jsonl")

    changed = [q for q in uk_questions if q["changes"]]
    logger.info("Questions changed: %d of %d (%.1f%%)",
                len(changed), len(uk_questions), 100 * len(changed) / len(uk_questions))
    logger.info("Most common replacements: %s", replaced_words.most_common(10))
    for q in changed[:5]:
        logger.info("  %s  ->  %s", q["original_question"], q["question"])


if __name__ == "__main__":
    main()