"""Turn SQuAD into a retrieval dataset.

SQuAD pairs each question with the paragraph it was written about. For
retrieval we need two separate things: a corpus of unique paragraphs to
search, and a list of questions that each point to their gold paragraph.
"""

import json
import random
from pathlib import Path
from typing import Any

from datasets import Dataset, load_dataset


def load_squad(split: str = "validation") -> Dataset:
    #It downloads SQuAD from the internet and we get all 10,570 questions with their paragraphs
    return load_dataset("rajpurkar/squad", split=split)


def build_corpus(dataset: Dataset) -> tuple[list[dict[str, str]], dict[str, str]]:
    """Collect each unique paragraph once and give it an ID.

    Returns:
        corpus: one {"pid", "title", "text"} record per unique paragraph.
        context_to_pid: maps paragraph text to its ID, so questions can be
            linked to their gold paragraph.
    """
    corpus: list[dict[str, str]] = []
    context_to_pid: dict[str, str] = {}

    for example in dataset:
        context = example["context"]
        if context not in context_to_pid:  # dict lookup is O(1)
            pid = f"p{len(corpus)}"
            context_to_pid[context] = pid
            corpus.append({"pid": pid, "title": example["title"], "text": context})

    return corpus, context_to_pid


def build_questions(
    dataset: Dataset,
    context_to_pid: dict[str, str],
    n: int = 500,
    seed: int = 42,
) -> list[dict[str, Any]]:
    """Sample n questions reproducibly and attach the ID of their gold paragraph."""
    if n > len(dataset):
        raise ValueError(f"Requested {n} questions, but the split has only {len(dataset)}.")

    rng = random.Random(seed)  # own generator: same sample every run
    indices = sorted(rng.sample(range(len(dataset)), k=n))

    questions = []
    for i in indices:
        example = dataset[i]
        questions.append(
            {
                "qid": example["id"],
                "question": example["question"].strip(),
                "answers": example["answers"]["text"],  # keep all gold answers
                "gold_pid": context_to_pid[example["context"]],
            }
        )
    return questions


def save_jsonl(records: list[dict[str, Any]], path: Path) -> None:
    """Write one JSON object per line, creating the folder if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read a JSONL file back into a list of dicts."""
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
    
