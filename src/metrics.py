"""Retrieval metrics. Each question has exactly one gold passage."""


def _check_lengths(retrieved: list[list[str]], gold: list[str]) -> None:
    if len(retrieved) != len(gold):
        raise ValueError(f"Got {len(retrieved)} result lists but {len(gold)} gold IDs.")
    if not gold:
        raise ValueError("Cannot compute metrics on zero questions.")


def recall_at_k(retrieved: list[list[str]], gold: list[str], k: int) -> float:
    """Fraction of questions whose gold passage is among the top k results."""
    _check_lengths(retrieved, gold)
    hits = sum(g in results[:k] for results, g in zip(retrieved, gold))
    return hits / len(gold)


def mrr(retrieved: list[list[str]], gold: list[str]) -> float:
    """Mean reciprocal rank: average of 1/rank of the gold passage (0 if missing)."""
    _check_lengths(retrieved, gold)
    total = 0.0
    for results, g in zip(retrieved, gold):
        if g in results:
            total += 1 / (results.index(g) + 1)  # index 0 → rank 1
    return total / len(gold)